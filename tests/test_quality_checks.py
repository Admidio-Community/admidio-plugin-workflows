"""EN: Exercise real embedded language and PHP policy code against fixtures.
DE: Eingebetteten Sprach- und PHP-Prüfcode anhand von Testdaten prüfen.
"""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import textwrap
import unittest

ROOT = Path(__file__).resolve().parents[1]

def policy(filename):
    source = (ROOT / ".github/workflows" / filename).read_text(encoding="utf-8")
    return textwrap.dedent(source.split("python3 - <<'PY'\n", 1)[1].split("\n          PY\n", 1)[0]) + "\n"

LANG = policy("plugin-code-check.yml")
PHP = policy("plugin-php-check.yml")

def run_policy(script, files, languages="de de-DE", fake_php=False, env_overrides=None):
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        for name, value in files.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(value, encoding="utf-8")
        env = dict(os.environ, REQUIRED_LANGUAGES=languages, GITHUB_STEP_SUMMARY=str(root / "summary"))
        if fake_php:
            stub = root / "bin/php"
            stub.parent.mkdir()
            stub.write_text("""#!/usr/bin/env python3
import pathlib, sys
p = pathlib.Path(sys.argv[-1])
t = p.read_text()
if "BAD" in t:
    print("Parse error: synthetic on line 3")
    sys.exit(1)
if "WARN" in t:
    print("Deprecated: synthetic on line 4")
print("No syntax errors detected")
""", encoding="utf-8")
            stub.chmod(0o755)
            env["PATH"] = str(stub.parent) + os.pathsep + env["PATH"]
        env.update(env_overrides or {})
        result = subprocess.run(["python3", "-"], input=script, text=True, capture_output=True, cwd=root, env=env)
        return result

def xml(*names):
    return "<language>" + "".join(f'<string name="{name}">Text</string>' for name in names) + "</language>"

GOOD = {"languages/en.xml": xml("A", "B"), "languages/de.xml": xml("A", "B"),
        "languages/de-DE.xml": xml("A", "B")}

class LanguageTests(unittest.TestCase):
    def assert_result(self, files, expected, message=None, languages="de de-DE"):
        result = run_policy(LANG, files, languages)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        if message:
            self.assertIn(message, result.stdout)

    def test_valid(self): self.assert_result(GOOD, 0)
    def test_missing_english(self): self.assert_result({k:v for k,v in GOOD.items() if not k.endswith("en.xml")}, 1, "English reference file missing")
    def test_no_files_default(self): self.assert_result({}, 1)
    def test_explicit_no_languages(self): self.assert_result({}, 0, "No language files requested", "")
    def test_missing_reference_with_other_language(self): self.assert_result({"languages/fr.xml": xml("A")}, 1, "English reference file missing", "")
    def test_missing_required(self): self.assert_result({k:v for k,v in GOOD.items() if not k.endswith("de-DE.xml")}, 1, "Required language file missing")
    def test_missing_key(self): self.assert_result(dict(GOOD, **{"languages/de.xml": xml("A")}), 1, "Missing key")
    def test_extra_key(self): self.assert_result(dict(GOOD, **{"languages/de.xml": xml("A", "B", "C")}), 1, "Key absent")
    def test_duplicate(self): self.assert_result(dict(GOOD, **{"languages/de.xml": xml("A", "B", "B")}), 1, "Duplicate key")
    def test_malformed_xml(self): self.assert_result(dict(GOOD, **{"languages/de.xml": "<broken>"}), 1, "invalid XML")
    def test_missing_name(self): self.assert_result(dict(GOOD, **{"languages/de.xml": "<language><string>x</string></language>"}), 1, "Missing or empty string name")
    def test_empty_name(self): self.assert_result(dict(GOOD, **{"languages/de.xml": xml("")}), 1, "Missing or empty string name")
    def test_blank_file(self): self.assert_result(dict(GOOD, **{"languages/de.xml": "<language/>"}), 1, "No named strings")
    def test_whitespace_key(self): self.assert_result(dict(GOOD, **{"languages/de.xml": xml(" A", "B")}), 1, "Whitespace in key")
    def test_invalid_language_code(self): self.assert_result(GOOD, 1, "Invalid language code", "../de")
    def test_optional_malformed(self): self.assert_result(dict(GOOD, **{"languages/fr.xml": "<bad>"}), 1, "invalid XML")

class PHPTests(unittest.TestCase):
    def assert_result(self, files, expected, message=None, fake=True):
        result = run_policy(PHP, files, fake_php=fake)
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        if message:
            self.assertIn(message, result.stdout)
    def test_valid(self): self.assert_result({"a.php": "OK"}, 0, "1 PHP files")
    def test_no_php_files(self): self.assert_result({}, 1, "No PHP files")
    def test_syntax_error(self): self.assert_result({"a.php": "BAD"}, 1, "::error file=a.php,line=3")
    def test_deprecation(self): self.assert_result({"a.php": "WARN"}, 0, "::warning file=a.php,line=4")
    def test_vendor_git_excluded(self): self.assert_result({"good.php":"OK","vendor/bad.php":"BAD",".git/bad.php":"BAD"}, 0, "1 PHP files")
    def test_continue_after_error(self): self.assert_result({"a.php":"BAD","b.php":"WARN"}, 1, "2 PHP files")
    def test_dash_filename(self): self.assert_result({"-a.php":"OK"}, 0)
    def test_annotation_escaping(self): self.assert_result({"a%,b:c\n.php":"BAD"}, 1, "file=a%25%2Cb%3Ac%0A.php")
    @unittest.skipUnless(shutil.which("php"), "PHP not available locally / PHP lokal nicht verfügbar")
    def test_real_php_ok(self): self.assert_result({"real.php":"<?php echo 1;"}, 0, "1 PHP files", False)
    @unittest.skipUnless(shutil.which("php"), "PHP not available locally / PHP lokal nicht verfügbar")
    def test_real_php_invalid(self): self.assert_result({"real.php":"<?php function broken( {"}, 1, "::error", False)

if __name__ == "__main__":
    unittest.main(verbosity=2)
