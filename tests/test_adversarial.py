"""Reproductions for findings without one and for the adversarial pass.

    python tests/test_adversarial.py
"""

import os
import subprocess
import sys
import unittest

import test_validator_gaps as gaps


class Adversarial(unittest.TestCase):
    setUp = gaps.ValidatorGaps.setUp
    edit = gaps.ValidatorGaps.edit
    set_section = gaps.ValidatorGaps.set_section
    strict = gaps.ValidatorGaps.strict
    assert_flagged = gaps.ValidatorGaps.assert_flagged

    def test_finding5_utf8_output_on_legacy_console(self):
        result = subprocess.run(
            [sys.executable, str(gaps.VALIDATOR), str(self.plan)],
            capture_output=True,
            env={**os.environ, "PYTHONIOENCODING": "cp1252"},
        )
        self.assertIn("—", result.stdout.decode("utf-8"))

    def test_finding10_metric_pass_without_proof(self):
        (self.plan / "METRICS_TRACKER.md").write_text(
            "| Metric | Target | Dataset hash | Value | Commit | Gate phase | Result |\n"
            "|---|---|---|---|---|---|---|\n"
            "| WER | < 10% | — | 8% | — | PHASE_02 | PASS |\n",
            encoding="utf-8",
        )
        self.assert_flagged("WER")

    def test_non_utf8_file_is_reported_not_crashed(self):
        text = self.tracker.read_text(encoding="utf-8")
        self.tracker.write_text(text, encoding="utf-16")
        self.assert_flagged("UTF-8")

    def test_prerequisite_cycle(self):
        first = next((self.plan / "phases").glob("PHASE_01_*.md"))
        self.edit(first, r"- Prerequisites: [^\n]*", "- Prerequisites: PHASE_03.")
        self.assert_flagged("circular")

    def test_verified_before_prerequisite(self):
        self.edit(self.tracker, r"\| VERIFIED \|", "| PENDING |")
        self.edit(self.tracker, r"\| IN_PROGRESS \| PHASE_01", "| VERIFIED | PHASE_01")
        result = self.strict()
        self.assertIn("before its prerequisite PHASE_01", result.stdout)

    def test_verified_with_failing_tests(self):
        self.edit(self.tracker, r"14 passed, 0 failed", "9 passed, 5 failed")
        self.assert_flagged("failing tests")

    def test_missing_evidence_file(self):
        self.edit(self.tracker, r"evidence/phase_01/pytest-unit\.log", "evidence/nope/missing.log")
        self.assert_flagged("missing.log")

    def test_missing_test_tracker(self):
        (self.plan / "TEST_TRACKER.md").unlink()
        self.assert_flagged("TEST_TRACKER.md")

    def test_duplicate_requirement_id(self):
        path = self.plan / "REQUIREMENTS.md"
        text = path.read_text(encoding="utf-8")
        path.write_text(text + "\n## FR-001 - same id again\n", encoding="utf-8")
        self.assert_flagged("FR-001 is defined twice")

    def test_escaped_pipe_in_cell(self):
        self.edit(self.tracker, r"HTTP endpoint and", "HTTP \\| endpoint and")
        result = self.strict()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_fenced_command(self):
        self.set_section(10, "```bash\npytest -q\n```")
        result = self.strict()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_misnamed_phase_file(self):
        (self.plan / "phases" / "PHASE-04-extra.md").write_text("# x\n", encoding="utf-8")
        self.assert_flagged("PHASE-04-extra.md")

    def test_exact_command_column(self):
        self.set_section(10, "| Test ID | Exact command |\n|---|---|\n| T1 | python -m pytest -q |")
        result = self.strict()
        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    unittest.main()
