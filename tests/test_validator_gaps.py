"""Reproductions for validator gaps found while applying PhaseLock to a real project.

Each gap test copies examples/worked-example, breaks one thing, and asks
`validate_plan.py --strict` to notice. All gap tests fail until the validator
is fixed. `test_baseline_*` must keep passing.

    python tests/test_validator_gaps.py
"""

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATOR = ROOT / "scripts" / "validate_plan.py"
EXAMPLE = ROOT / "examples" / "worked-example"


class ValidatorGaps(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.plan = Path(tmp.name) / "plan"
        shutil.copytree(EXAMPLE, self.plan)
        self.phase = next((self.plan / "phases").glob("PHASE_02_*.md"))
        self.tracker = self.plan / "EXECUTION_TRACKER.md"

    def edit(self, path, pattern, replacement):
        text = path.read_text(encoding="utf-8")
        new, count = re.subn(pattern, lambda m: replacement, text, count=1)
        self.assertEqual(count, 1, f"setup: {pattern!r} not found in {path.name}")
        path.write_text(new, encoding="utf-8")

    def set_section(self, number, body):
        text = self.phase.read_text(encoding="utf-8")
        new, count = re.subn(
            rf"(?ms)^(## {number}\. [^\n]*\n).*?(?=^## )",
            lambda m: m.group(1) + "\n" + body + "\n",
            text,
        )
        self.assertEqual(count, 1, f"setup: section {number} not found")
        self.phase.write_text(new, encoding="utf-8")

    def strict(self):
        return subprocess.run(
            [sys.executable, str(VALIDATOR), str(self.plan), "--strict"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )

    def assert_flagged(self, needle):
        result = self.strict()
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn(needle, result.stdout)

    def test_row_with_extra_cells_is_flagged(self):
        """A pasted-over row can push another row's cells into the table."""
        self.edit(self.tracker, r"(?m)^(\| PHASE_02 \|.*)$",
                  "| PHASE_02 | spliced | PENDING | a | b | c | d | e | f | g | h | i | j | k |")
        self.assert_flagged("cells")

    def test_baseline_example_passes(self):
        result = self.strict()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_gap1_verified_without_evidence(self):
        self.edit(
            self.tracker,
            r"`evidence/phase_01/pytest-unit\.log`, commit `ex7a1b2c` \(example\)",
            "—",
        )
        self.assert_flagged("PHASE_01")

    def test_gap2_unknown_prerequisite(self):
        self.edit(self.phase, r"- Prerequisites: [^\n]*", "- Prerequisites: PHASE_77 `VERIFIED`.")
        self.assert_flagged("PHASE_77")

    def test_gap2_unknown_requirement(self):
        self.edit(self.phase, r"- Requirements covered: [^\n]*", "- Requirements covered: FR-999.")
        self.assert_flagged("FR-999")

    def test_gap3_env_prefix_posix(self):
        self.set_section(10, "Run `PYTHONPATH=src python -m unittest`.")
        result = self.strict()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_gap3_env_prefix_powershell(self):
        self.set_section(10, "Run `$env:PYTHONPATH='src'; python -m unittest`.")
        result = self.strict()
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_gap4_empty_required_sections(self):
        self.set_section(8, "")
        self.set_section(9, "")
        self.assert_flagged("PHASE_02")


if __name__ == "__main__":
    unittest.main()
