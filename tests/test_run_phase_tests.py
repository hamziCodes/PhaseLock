"""The plan's section 10 commands are run, not just read."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RUNNER = Path(__file__).resolve().parent.parent / "scripts" / "run_phase_tests.py"
OK = 'python -c "print(\'Ran 3 tests\')"'
EMPTY = 'python -c "print(\'Ran 0 tests\')"'
BAD = 'python -c "raise SystemExit(3)"'
ONE = 'python -c "raise SystemExit(1)"'


def phase(rows):
    table = "".join(f"| {i} | {c} | {e} |\n" for i, c, e in rows)
    return ("# PHASE_01\n\n## 10. Test script specifications\n| ID | Command | Expected |\n"
            f"|---|---|---|\n{table}\n## 11. Audit\n| X-1 | `{BAD}` | not a test |\n")


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(self.tmp.cleanup)
        self.repo = Path(self.tmp.name)
        self.plan = self.repo / "project_plan"
        (self.plan / "phases").mkdir(parents=True)

    def write(self, rows):
        (self.plan / "phases" / "PHASE_01_x.md").write_text(phase(rows), encoding="utf-8")

    def git(self, *args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args],
                       cwd=self.repo, check=True, capture_output=True)

    def commit(self):
        if not (self.repo / ".git").exists():
            self.git("init", "-q")
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "x")

    def run_tool(self, *args):
        done = subprocess.run([sys.executable, str(RUNNER), str(self.plan), *args],
                              capture_output=True, text=True, encoding="utf-8")
        return done.returncode, done.stdout + done.stderr

    def record(self):
        return (self.plan / "TEST_RUNS.md").read_text(encoding="utf-8")

    def line(self, test_id):
        return next(x for x in self.record().splitlines() if x.startswith(f"| {test_id} |"))


class TestRun(Case):
    def test_listing_runs_nothing(self):
        self.write([("P01-A", f"`{BAD}`", "ok")])
        code, out = self.run_tool()
        self.assertEqual(code, 0, out)
        self.assertIn("P01-A", out)
        self.assertNotIn("X-1", out)
        self.assertFalse((self.plan / "TEST_RUNS.md").exists())

    def test_results_and_commit_are_recorded(self):
        self.write([("P01-A", f"`{OK}`", "all pass"), ("P01-B", f"`{BAD}`", "all pass"),
                    ("P01-C", f"`{ONE}`", "no matches (exit 1)"), ("P01-D", "manual, HI-011", "seen"),
                    ("P01-E", "`tool --check <id>`", "present")])
        self.commit()
        code, out = self.run_tool("--run")
        self.assertEqual(code, 1, out)
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.repo, capture_output=True,
                              text=True).stdout.strip()
        self.assertIn(head, self.record())
        for test_id, result in (("P01-A", "PASS"), ("P01-B", "FAIL"), ("P01-C", "PASS"),
                                ("P01-D", "MANUAL"), ("P01-E", "NOT_RUN")):
            self.assertIn(f"| {result} |", self.line(test_id))

    def test_zero_tests_is_a_failure(self):
        self.write([("P01-A", f"`{EMPTY}`", "all pass")])
        code, _ = self.run_tool("--run")
        self.assertEqual(code, 1)
        self.assertIn("no tests ran", self.line("P01-A"))

    def test_the_phrase_inside_other_output_is_not_a_test_summary(self):
        self.write([("P01-A", '`python -c "print(\'+ rejects when no tests ran\')"`', "ok")])
        self.assertEqual(self.run_tool("--run")[0], 0)

    def test_pytest_and_dart_empty_runs_are_failures(self):
        self.write([("P01-A", '`python -c "print(\'= no tests ran in 0.01s =\')"`', "ok"),
                    ("P01-B", '`python -c "print(\'No tests ran.\')"`', "ok")])
        self.run_tool("--run")
        self.assertIn("| FAIL |", self.line("P01-A"))
        self.assertIn("| FAIL |", self.line("P01-B"))

    def test_skip_needs_a_reason_and_is_not_a_pass(self):
        self.write([("P01-A", f"`{BAD}`", "ok")])
        code, _ = self.run_tool("--run", "--skip", "P01-A=needs a paid key")
        self.assertEqual(code, 1)  # nothing ran
        self.assertIn("| NOT_RUN |", self.line("P01-A"))
        self.assertIn("needs a paid key", self.line("P01-A"))
        self.assertNotEqual(self.run_tool("--run", "--skip", "P01-A")[0], 0)

    def test_output_is_not_copied_into_the_record(self):
        self.write([("P01-A", '`python -c "print(\'hunter2secret\')"`', "ok")])
        self.run_tool("--run")
        self.assertNotIn("hunter2secret\n", self.record().split("| P01-A |")[1].split("|")[3])

    def test_no_section_10_tests_is_a_failure(self):
        (self.plan / "phases" / "PHASE_01_x.md").write_text("# PHASE_01\n", encoding="utf-8")
        self.assertEqual(self.run_tool("--run")[0], 1)


@unittest.skipUnless(shutil.which("git"), "git is needed")
class TestStale(Case):
    def test_evidence_goes_stale_when_code_changes_not_when_the_plan_does(self):
        self.write([("P01-A", f"`{OK}`", "ok")])
        self.commit()
        self.run_tool("--run")
        self.commit()
        self.assertEqual(self.run_tool("--check")[0], 0)
        (self.repo / "app.py").write_text("x = 1\n", encoding="utf-8")
        self.commit()
        code, out = self.run_tool("--check")
        self.assertEqual(code, 1, out)
        self.assertIn("app.py", out)

    def test_uncommitted_code_and_failures_do_not_check_out(self):
        self.write([("P01-A", f"`{OK}`", "ok")])
        self.commit()
        (self.repo / "app.py").write_text("x = 1\n", encoding="utf-8")
        self.run_tool("--run")
        self.assertEqual(self.run_tool("--check")[0], 1)


if __name__ == "__main__":
    unittest.main()
