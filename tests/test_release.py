"""EN: Exercise production release steps in temporary repositories.
DE: Produktive Release-Schritte in temporären Repositories testen.
No GitHub writes / Keine GitHub-Schreibzugriffe.
"""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import textwrap
import unittest

WORKFLOW = (Path(__file__).resolve().parents[1] / ".github/workflows/plugin-release.yml").read_text()
STEPS = {}
for name, block in re.findall(r"^      - name: ([^\n]+)\n(.*?)(?=^      - name: |\Z)", WORKFLOW, re.M | re.S):
    if "        run: |\n" in block:
        STEPS[name.split(" / ")[0]] = textwrap.dedent(block.split("        run: |\n", 1)[1])


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.envfile = self.root / "env"
        self.envfile.touch()
        self.summary = self.root / "summary"
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.env = dict(os.environ, GITHUB_REF_TYPE="tag", GITHUB_REF_NAME="v1.2.3",
                        PLUGIN_NAME="example", RELEASE_TITLE="Example",
                        VERSION_CONSTANT="src.php:APP_VERSION",
                        README_FILES="README.md README.de.md", README_PATTERN="Version {version}",
                        CHANGELOG_FILE="CHANGELOG.md", INSTALL_NOTE_DE="DE Hinweis",
                        INSTALL_NOTE_EN="EN note", RUNNER_TEMP=str(self.root),
                        GITHUB_ENV=str(self.envfile), GITHUB_STEP_SUMMARY=str(self.summary),
                        GITHUB_REPOSITORY="example/repo", PATH=str(self.bin)+os.pathsep+os.environ["PATH"])
        self.git("init", "-q")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.version("1.2.3")

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, stderr=subprocess.PIPE, text=True).strip()

    def write(self, name, data):
        file = self.repo / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(data)

    def version(self, value):
        self.env["GITHUB_REF_NAME"] = "v"+value
        self.write("plugin.json", json.dumps({"version": value}))
        self.write("README.md", "Version "+value+"\n")
        self.write("README.de.md", "Version "+value+"\n")
        self.write("src.php", "<?php const APP_VERSION = '"+value+"';\n")
        self.write("languages/en.xml", "<strings><string name='x'>X</string></strings>")
        self.write("CHANGELOG.md", "## "+value+" (today)\nNew feature\n## 0.1.0\nOld\n")
        self.write(".gitattributes", "/docs export-ignore\n")
        self.write("docs/internal.txt", "not shipped")

    def commit(self, annotated=False, tag=True):
        self.git("add", ".")
        self.git("commit", "-qm", "Fixture")
        if tag:
            self.git("tag", *(["-a", "-m", "Fixture"] if annotated else []), self.env["GITHUB_REF_NAME"])
        self.env["GITHUB_SHA"] = self.git("rev-parse", "HEAD")

    def run_step(self, name, success=True):
        result = subprocess.run(["bash", "-e", "-o", "pipefail", "-c", STEPS[name]],
                                cwd=self.repo, env=self.env, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stdout+result.stderr)
        if success:
            self.env.update(line.split("=", 1) for line in self.envfile.read_text().splitlines())
        return result

    def metadata(self, success=True, **kwargs):
        self.commit(**kwargs)
        return self.run_step("Validate release metadata", success)

    def package(self, success=True):
        self.metadata()
        return self.run_step("Build and verify ZIP", success)

    def test_valid(self):
        self.metadata()
        self.assertEqual(self.env["VERSION"], "1.2.3")
        self.assertEqual(self.env["PRERELEASE"], "false")
        self.assertEqual((Path(self.env["RELEASE_DIR"])/"release-notes.md").read_text(), "New feature\n")

    def test_annotated(self):
        self.metadata(annotated=True)

    def test_prerelease(self):
        self.version("4.0.0-beta.1+build-1")
        self.metadata()
        self.assertEqual(self.env["PRERELEASE"], "true")

    def test_build_only(self):
        self.version("1.2.3+build-1")
        self.metadata()
        self.assertEqual(self.env["PRERELEASE"], "false")

    def test_leading_zero(self):
        self.version("01.2.3")
        self.metadata(False)

    def test_invalid_prerelease(self):
        self.version("1.2.3-01")
        self.metadata(False)

    def test_non_semver(self):
        self.version("1.2")
        self.metadata(False)

    def test_branch(self):
        self.env["GITHUB_REF_TYPE"] = "branch"
        self.metadata(False)

    def test_tag_missing(self):
        self.metadata(False, tag=False)

    def test_wrong_commit(self):
        self.commit()
        self.write("other.txt", "change")
        self.commit(tag=False)
        self.run_step("Validate release metadata", False)

    def test_plugin_name(self):
        self.env["PLUGIN_NAME"] = "-bad"
        self.metadata(False)

    def test_manifest(self):
        self.write("plugin.json", '{"version":"1.2.4"}')
        self.metadata(False)

    def test_bad_json(self):
        self.write("plugin.json", "{")
        self.metadata(False)

    def test_constant_mismatch(self):
        self.write("src.php", "<?php const APP_VERSION = '1.2.4';")
        self.metadata(False)

    def test_missing_readme(self):
        (self.repo/"README.de.md").unlink()
        self.metadata(False)

    def test_version_prefix(self):
        self.write("README.md", "Version 1.2.30")
        self.metadata(False)

    def test_version_suffix(self):
        self.write("README.md", "Version 1.2.3-beta")
        self.metadata(False)

    def test_custom_ere(self):
        self.env["README_PATTERN"] = r"^\*\*Version {version}\*\*$"
        for name in ("README.md", "README.de.md"):
            self.write(name, "**Version 1.2.3**")
        self.metadata()

    def test_invalid_pattern(self):
        self.env["README_PATTERN"] = "[{version}"
        self.metadata(False)

    def test_missing_changelog(self):
        self.write("CHANGELOG.md", "## 1.2.30")
        self.metadata(False)

    def test_duplicate_changelog(self):
        self.write("CHANGELOG.md", "## 1.2.3\nHi\n## 1.2.3\nHi")
        self.metadata(False)

    def test_optional_disabled(self):
        self.env.update(VERSION_CONSTANT="", README_FILES="", CHANGELOG_FILE="")
        self.metadata()

    def test_path_escape(self):
        self.env["README_FILES"] = "../outside"
        (self.root/"outside").write_text("Version 1.2.3")
        self.metadata(False)

    def test_manifest_excluded(self):
        self.write(".gitattributes", "/plugin.json export-ignore\n")
        self.package(False)

    def test_php_missing(self):
        self.write(".gitattributes", "/src.php export-ignore\n")
        self.package(False)

    def test_symlink(self):
        (self.repo/"link").symlink_to("src.php")
        self.package(False)

    @unittest.skipUnless(shutil.which("php"), "PHP unavailable / PHP fehlt")
    def test_real_package_and_notes(self):
        import hashlib, zipfile
        self.package()
        output = Path(self.env["RELEASE_DIR"])
        archive = output/"example-1.2.3.zip"
        with zipfile.ZipFile(archive) as z:
            self.assertIn("example/plugin.json", z.namelist())
            self.assertNotIn("example/docs/internal.txt", z.namelist())
        self.assertEqual(self.env["SHA256"], hashlib.sha256(archive.read_bytes()).hexdigest())
        self.run_step("Prepare release notes")
        notes = (output/"release-notes.md").read_text()
        for value in ("New feature", "DE Hinweis", "EN note", self.env["SHA256"]):
            self.assertIn(value, notes)

    @unittest.skipUnless(shutil.which("php"), "PHP unavailable / PHP fehlt")
    def test_php_error(self):
        self.env["VERSION_CONSTANT"] = ""
        self.write("src.php", "<?php function invalid( {")
        self.package(False)

    @unittest.skipUnless(shutil.which("php"), "PHP unavailable / PHP fehlt")
    def test_bad_xml(self):
        self.write("languages/en.xml", "<strings>")
        self.package(False)

    def fake_publish(self, remote_ok=True, checksum_ok=True, prerelease=False, generated=False):
        import hashlib
        self.metadata()
        output = Path(self.env["RELEASE_DIR"])
        archive = output/"example-1.2.3.zip"
        archive.write_bytes(b"fixture")
        self.env.update(SHA256=hashlib.sha256(archive.read_bytes()).hexdigest() if checksum_ok else "0"*64,
                        PRERELEASE=str(prerelease).lower(), CHANGELOG_FILE="" if generated else "CHANGELOG.md",
                        FAKE_REMOTE=self.env["RELEASE_COMMIT"] if remote_ok else "wrong", FAKE_LOG=str(self.root/"publish"))
        gh = self.bin/"gh"
        gh.write_text('#!/bin/bash\nif [[ "$1" == api ]]; then printf "%s\\n" "$FAKE_REMOTE"; else printf "%s\\n" "$@" > "$FAKE_LOG"; fi\n')
        gh.chmod(0o755)
        self.run_step("Publish release", remote_ok and checksum_ok)
        log = self.root/"publish"
        if remote_ok and checksum_ok:
            args = log.read_text().splitlines()
            self.assertIn("--verify-tag", args)
            self.assertIn("example-1.2.3.zip", args)
            self.assertEqual("--prerelease" in args, prerelease)
            self.assertEqual("--generate-notes" in args, generated)
        else:
            self.assertFalse(log.exists())

    def test_publish_arguments(self):
        self.fake_publish(prerelease=True, generated=True)

    def test_publish_tag_changed(self):
        self.fake_publish(remote_ok=False)

    def test_publish_checksum_changed(self):
        self.fake_publish(checksum_ok=False)


if __name__ == "__main__":
    unittest.main(verbosity=2)
