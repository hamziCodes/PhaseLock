"""The runner must read the table the phase template actually ships."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import run_phase_tests as runner  # noqa: E402

TEMPLATE = (ROOT / "templates/plan/phases/PHASE_TEMPLATE.md").read_text(encoding="utf-8")
HEADER = next(x for x in TEMPLATE.splitlines() if x.startswith("| Test ID"))


class TemplateLayoutTests(unittest.TestCase):
    def plan(self, body):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        plan = Path(temp.name) / "project_plan"
        (plan / "phases").mkdir(parents=True)
        (plan / "phases/PHASE_01_a.md").write_text(
            f"## 10. Test script specifications\n{body}\n## 11. Audit\n", encoding="utf-8")
        return plan

    def table(self, command, assertions="ok"):
        rule = "|---|---|---|---|---|---|---|"
        return f"{HEADER}\n{rule}\n| T-1 | Unit | `t.py` | {command} | None | {assertions} | Yes |"

    def test_command_is_read_from_the_command_column(self):
        found = runner.tests_in(self.plan(self.table("`python t.py`")))
        self.assertEqual(found, [("T-1", "python t.py", "")])

    def test_exit_code_in_assertions(self):
        plan = self.plan(self.table('`python -c "raise SystemExit(3)"`', "Exit 3"))
        self.assertEqual(runner.main([str(plan), "--run"]), 0)

    def test_nothing_ran_is_not_a_pass(self):
        for body in (self.table("run it by hand"), "Run `pytest` yourself."):
            plan = self.plan(body)
            self.assertEqual(runner.main([str(plan), "--run"]), 1)
            self.assertEqual(runner.main([str(plan), "--check"]), 1)

    def test_worked_example_commands_are_found(self):
        found = runner.tests_in(ROOT / "examples/worked-example")
        self.assertEqual(len(found), 11)
        self.assertTrue(all(command for _, command, _ in found))


if __name__ == "__main__":
    unittest.main()
