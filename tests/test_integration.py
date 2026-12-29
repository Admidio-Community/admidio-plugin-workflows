"""EN: Exercise production run blocks using isolated synthetic Admidio-style repositories.
DE: Produktive run-Blöcke mit isolierten synthetischen Admidio-ähnlichen Repositories prüfen.
No private plugin content, release publication or GitHub writes / Keine privaten Plugin-Inhalte,
Release-Veröffentlichung oder GitHub-Schreibzugriffe.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import textwrap
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VER = "1.2.3-beta.1+fixture-1"


def step(workflow, title):
    source = (ROOT / ".github/workflows" / workflow).read_text(encoding="utf-8")
    blocks = re.findall(r"^      - name: ([^\n]+)\n(.*?)(?=^      - name: |\Z)", source, re.M | re.S)
    matches = []
    for name, body in blocks:
        if name.split(" / ")[0] != title:
            continue
        if "        run: |\n" in body:
            matches.append(textwrap.dedent(body.split("        run: |\n", 1)[1]))
        else:
            inline = re.search(r"^        run: ([^\n]+)$", body, re.M)
            if inline:
                matches.append(inline[1])
    if len(matches) != 1:
        raise AssertionError(f"Missing/ambiguous production step / Fehlender/mehrdeutiger Prüfschritt: {title}")
    return matches[0]


def run(args, cwd, env):
    return subprocess.run(args, cwd=cwd, env=env, text=True, capture_output=True, timeout=360)


def check(condition, message):
    if not condition:
        raise AssertionError(message)


class Fixture:
    def __init__(self, base, label, single_readme=False):
        self.base = base / label
        self.repo = self.base / "plugin"
        self.repo.mkdir(parents=True)
        self.temp = self.base / "runner"
        self.temp.mkdir()
        self.summary = self.base / "summary"
        self.envfile = self.base / "env"
        self.envfile.touch()
        self.env = {key: value for key, value in os.environ.items()
                    if key not in {"GH_TOKEN", "GITHUB_TOKEN", "GH_ENTERPRISE_TOKEN"}}
        self.env.update(GITHUB_WORKSPACE=str(self.repo), RUNNER_TEMP=str(self.temp),
                        GITHUB_ENV=str(self.envfile), GITHUB_STEP_SUMMARY=str(self.summary),
                        REQUIRED_LANGUAGES="de de-DE", PHPSTAN_LEVEL="2",
                        ADMIDIO_REF="master", GITHUB_REF_TYPE="tag", GITHUB_REF_NAME="v"+VER,
                        PLUGIN_NAME="integrationfixture", RELEASE_TITLE="Synthetic integration fixture",
                        VERSION_CONSTANT="src/Probe.php:FIXTURE_VERSION",
                        README_FILES="README.md README.de.md", README_PATTERN="Version {version}",
                        CHANGELOG_FILE="CHANGELOG.md", INSTALL_NOTE_DE="Nur Testdaten",
                        INSTALL_NOTE_EN="Synthetic test data only", SEMGREP_BLOCKING="true",
                        SEMGREP_EXCLUDE_RULES="", SEMGREP_CONFIGS="fixture-rules.yml")
        self.write("plugin.json", json.dumps({"name":"Integration fixture", "version":VER}))
        self.write("README.md", f"# Synthetic fixture\nVersion {VER}\n")
        if not single_readme:
            self.write("README.de.md", f"# Synthetische Testdaten\nVersion {VER}\n")
        self.write("CHANGELOG.md", f"## {VER}\nSynthetic changes / Synthetische Änderungen\n")
        self.write(".gitattributes", "/docs export-ignore\n/.github export-ignore\n/fixture-rules.yml export-ignore\n")
        self.write("docs/internal.md", "Example documentation / Beispieldokumentation")
        self.write(".github/workflows/test.yml", "# Synthetic packaging fixture\n")
        self.write("plugin.php", "<?php\nrequire_once __DIR__ . '/src/Probe.php';\n")
        self.write("src/Probe.php", f"""<?php
use Admidio\\Infrastructure\\Language;
const FIXTURE_VERSION = '{VER}';
function fixtureLanguage(Language $language): string {{
    return $language->get('FIXTURE_TITLE');
}}
""")
        for code, word in (("en", "Test"), ("de", "Prüfung"), ("de-DE", "Prüfung")):
            self.write(f"languages/{code}.xml", f'<strings><string name="FIXTURE_TITLE">{word}</string></strings>')
        self.write("fixture-rules.yml", """rules:
  - id: fixture-marker
    languages: [php]
    message: Synthetic integration marker
    severity: WARNING
    pattern: echo "AC_CI_MARKER";
""")
        self.git("init", "-q")
        self.git("config", "user.name", "Integration Fixture")
        self.git("config", "user.email", "fixture@example.invalid")

    def write(self, name, content):
        path = self.repo / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def git(self, *args):
        p = run(["git", *args], self.repo, self.env)
        check(p.returncode == 0, "Git fixture failure / Git-Testdatenfehler: "+p.stderr)
        return p.stdout.strip()

    def commit_tag(self):
        self.git("add", ".")
        self.git("commit", "-qm", "Synthetic integration fixture")
        self.git("tag", "-a", self.env["GITHUB_REF_NAME"], "-m", "Local test tag only")
        self.env["GITHUB_SHA"] = self.git("rev-parse", "HEAD")

    def execute(self, workflow, title, *, expected=0, contains=None):
        p = run(["bash", "-e", "-o", "pipefail", "-c", step(workflow, title)], self.repo, self.env)
        output = p.stdout + p.stderr
        # EN: Hide expected failure annotations from CI. DE: Erwartete Fehlerannotationen in CI verbergen.
        check(p.returncode == expected, f"{title}: expected/erwartet {expected}, got/erhalten {p.returncode}\n{output}")
        if contains:
            check(contains in output, f"{title}: expected diagnostic missing / erwartete Diagnose fehlt: {contains}\n{output}")
        if expected == 0:
            self.env.update(line.split("=", 1) for line in self.envfile.read_text().splitlines())
        print(f"PASS / BESTANDEN: {title} ({'positive' if expected == 0 else 'negative'} case / Testfall)")
        return output


def syntax(base):
    f = Fixture(base, "syntax")
    version = run(["php", "-r", "echo PHP_VERSION;"], f.repo, f.env)
    check(version.returncode == 0, "PHP unavailable / PHP fehlt")
    check(version.stdout.startswith(os.environ["EXPECTED_PHP"]+"."), "Unexpected PHP version / Falsche PHP-Version: "+version.stdout)
    print("PHP "+version.stdout)
    f.execute("plugin-php-check.yml", "PHP syntax")
    f.execute("plugin-code-check.yml", "Check language files")
    f.write("src/broken.php", "<?php function bad( {")
    f.execute("plugin-php-check.yml", "PHP syntax", expected=1, contains="::error")
    (f.repo / "src/broken.php").unlink()
    f.write("languages/de.xml", "<strings><string name='OTHER'>Other</string></strings>")
    f.execute("plugin-code-check.yml", "Check language files", expected=1, contains="Missing key")


def core(base):
    f = Fixture(base, "core")
    f.execute("plugin-code-check.yml", "Fetch Admidio core")
    result = run(["git", "-C", str(f.temp / "admidio"), "rev-parse", "HEAD"], f.repo, f.env)
    check(result.returncode == 0 and len(result.stdout.strip()) == 40, "Missing core commit / Kern-Commit fehlt")
    print("Admidio core commit / Kern-Commit: "+result.stdout.strip())
    f.execute("plugin-code-check.yml", "PHPStan")
    probe = f.repo / "src/Probe.php"
    probe.write_text(probe.read_text().replace("->get(", "->fixtureNonexistentMethod("), encoding="utf-8")
    f.execute("plugin-code-check.yml", "PHPStan", expected=1, contains="fixtureNonexistentMethod")


def package(base):
    for single in (False, True):
        f = Fixture(base, "single-readme" if single else "bilingual", single_readme=single)
        f.commit_tag()
        if single:
            f.execute("plugin-release.yml", "Validate release metadata", expected=1, contains="missing file")
            f.env["README_FILES"] = "README.md"
        f.execute("plugin-code-check.yml", "Check language files")
        f.execute("plugin-php-check.yml", "PHP syntax")
        f.execute("plugin-release.yml", "Validate release metadata")
        check(f.env["PRERELEASE"] == "true", "Prerelease recognition failed / Vorabversion nicht erkannt")
        f.execute("plugin-release.yml", "Build and verify ZIP")
        f.execute("plugin-release.yml", "Prepare release notes")
        directory = Path(f.env["RELEASE_DIR"])
        name = f"integrationfixture-{VER}.zip"
        archive = directory / name
        with zipfile.ZipFile(archive) as z:
            names = z.namelist()
            check(z.testzip() is None, "Corrupt ZIP / Beschädigtes ZIP")
            check("integrationfixture/plugin.json" in names and "integrationfixture/src/Probe.php" in names,
                  "Package missing required files / Pflichtdateien fehlen")
            check(not any("/docs/" in n or "/.github/" in n for n in names), "Export exclusions failed / Export-Ausschlüsse fehlgeschlagen")
        checksum = hashlib.sha256(archive.read_bytes()).hexdigest()
        notes = (directory/"release-notes.md").read_text()
        check(checksum == f.env["SHA256"] and checksum in notes, "Checksum mismatch / Prüfsummenabweichung")
        check("Nur Testdaten" in notes and "Synthetic test data only" in notes, "Missing bilingual notes / Zweisprachige Hinweise fehlen")
        print("PASS / BESTANDEN: verified local package / geprüftes lokales Paket; no publication / keine Veröffentlichung")


def dependencies(base):
    f = Fixture(base, "dependencies")
    # EN: Public inert interface package, not private plugin dependencies.
    # DE: Öffentliches Schnittstellenpaket, keine privaten Plugin-Abhängigkeiten.
    f.write("composer.json", json.dumps({
        "name": "fixture/integration", "require": {"psr/log": "3.0.2"}
    }))
    result = run(["composer", "update", "--no-plugins", "--no-scripts", "--no-interaction",
                  "--no-audit", "--prefer-dist"], f.repo, f.env)
    check(result.returncode == 0, "Composer fixture setup failed / Composer-Testaufbau fehlgeschlagen: "+result.stderr)
    lock = json.loads((f.repo / "composer.lock").read_text())
    check(any(p["name"] == "psr/log" and p["version"] == "3.0.2" for p in lock["packages"]),
          "Expected locked package missing / Erwartetes Lock-Paket fehlt")
    f.execute("plugin-security-scan.yml", "Composer audit")
    f.write("src/Probe.php", '<?php function fixtureText(): string { return "fixture"; }')
    f.write("psalm.xml", """<?xml version="1.0"?>
<psalm errorLevel="1" resolveFromConfigFile="true"
       xmlns="https://getpsalm.org/schema/config">
  <projectFiles><directory name="src"/></projectFiles>
</psalm>
""")
    f.env["PSALM_CONFIG"] = "psalm.xml"
    f.execute("plugin-security-scan.yml", "Psalm taint analysis")
    # EN: Inert synthetic source-to-output flow; never served or executed.
    # DE: Inerter synthetischer Datenfluss; wird nie ausgeliefert oder ausgeführt.
    f.write("src/Probe.php", '<?php echo (string) $_GET["fixture"];')
    f.execute("plugin-security-scan.yml", "Psalm taint analysis", expected=2, contains="TaintedHtml")


def scanners(base):
    f = Fixture(base, "scanners")
    f.commit_tag()
    f.execute("plugin-security-scan.yml", "Gitleaks - secrets")
    f.execute("plugin-security-scan.yml", "Semgrep - static analysis")
    f.write("src/Marker.php", '<?php echo "AC_CI_MARKER";')
    f.execute("plugin-security-scan.yml", "Semgrep - static analysis", expected=1, contains="fixture-marker")
    f.env["SEMGREP_BLOCKING"] = "false"
    f.execute("plugin-security-scan.yml", "Semgrep - static analysis", contains="fixture-marker")
    f.env["SEMGREP_CONFIGS"] = "nonexistent-fixture-rule.yml"
    f.execute("plugin-security-scan.yml", "Semgrep - static analysis", expected=2, contains="::error")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["syntax", "core", "package", "scanners", "dependencies"])
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="admidio-integration-") as directory:
        globals()[args.mode](Path(directory))
