"""EN: Exercise candidate Semgrep exit policy with synthetic reports.
DE: Exit-Regeln des Semgrep-Kandidaten mit synthetischen Berichten prüfen.
No scanner/container is executed. / Kein Scanner/Container wird ausgeführt.
"""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / ".github/workflows/plugin-security-scan.yml"
text = SOURCE.read_text(encoding="utf-8")
script = text.split('python3 - "$REPORT_DIR/results.json" "$status" <<\'PY\'\n', 1)[1].split("\n          PY\n", 1)[0]
POLICY = "\n".join(line[10:] for line in script.splitlines()) + "\n"

FINDING = {"path": "src/a.php", "start": {"line": 2}, "check_id": "test.synthetic", "extra": {}}
CLEAN = {"results": [], "errors": []}
FOUND = {"results": [FINDING], "errors": []}

class TestPolicy(unittest.TestCase):
    def run_policy(self, status, blocking, report, expected, message=None):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            if report is not None:
                (path / "report.json").write_text(json.dumps(report) if not isinstance(report, str) else report)
            env = dict(os.environ, SEMGREP_BLOCKING=str(blocking).lower(), GITHUB_STEP_SUMMARY=str(path / "summary"))
            result = subprocess.run(["python3", "-", str(path / "report.json"), str(status)],
                                    input=POLICY, text=True, capture_output=True, env=env)
            self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
            if message:
                self.assertIn(message, result.stdout)
            self.assertTrue((path / "summary").is_file())
            return result.stdout, (path / "summary").read_text()
    def test_clean_advisory(self): self.run_policy(0, False, CLEAN, 0)
    def test_clean_blocking(self): self.run_policy(0, True, CLEAN, 0)
    def test_findings_advisory(self): self.run_policy(1, False, FOUND, 0, "::warning")
    def test_findings_blocking(self): self.run_policy(1, True, FOUND, 1, "::error")
    def test_scanner_abort_advisory(self): self.run_policy(2, False, CLEAN, 2, "Scanner exit code")
    def test_scanner_abort_blocking(self): self.run_policy(2, True, CLEAN, 2)
    def test_docker_failure(self): self.run_policy(125, False, None, 2)
    def test_missing_report(self): self.run_policy(0, False, None, 2, "Missing or invalid")
    def test_malformed_report(self): self.run_policy(0, False, "{", 2)
    def test_invalid_schema(self): self.run_policy(0, False, {"results": {}}, 2)
    def test_errors_in_report(self): self.run_policy(0, False, {"results": [], "errors": [{}]}, 2)
    def test_status_0_with_findings(self): self.run_policy(0, False, FOUND, 2)
    def test_status_1_without_findings(self): self.run_policy(1, False, CLEAN, 2)
    def test_ignored_finding(self):
        item = dict(FINDING, extra={"is_ignored": True})
        self.run_policy(0, False, {"results": [item], "errors": []}, 0)
    def test_annotation_escaping(self):
        item = dict(FINDING, path="a%,b:c\n.php", check_id="abc|<tag>\n::error::")
        stdout, summary = self.run_policy(1, False, {"results": [item], "errors": []}, 0)
        self.assertIn("file=a%25%2Cb%3Ac%0A.php", stdout)
        self.assertNotIn("\n::error::", stdout)
        self.assertIn("&#124;&lt;tag&gt;", summary)

if __name__ == "__main__":
    unittest.main(verbosity=2)
