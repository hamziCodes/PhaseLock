"""The installer must not write outside the target through a link."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

INSTALL = Path(__file__).resolve().parents[1] / "scripts" / "install.py"


class InstallLinkTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.target = Path(temp.name) / "project"
        self.outside = Path(temp.name) / "outside"
        self.target.mkdir()
        self.outside.mkdir()

    def install(self, *args):
        return subprocess.run(
            [sys.executable, str(INSTALL), str(self.target), *args],
            capture_output=True, text=True, encoding="utf-8", errors="replace")

    def link(self, at, to):
        try:
            os.symlink(to, at, target_is_directory=to.is_dir())
        except OSError:
            self.skipTest("this system does not allow symlinks")

    def test_linked_folder_leaving_the_target_is_refused(self):
        at = self.target / ".agent-governance"
        if os.name == "nt":  # a junction needs no special rights
            import _winapi
            _winapi.CreateJunction(str(self.outside), str(at))
        else:
            self.link(at, self.outside)
        for args in ((), ("--force",), ("--dry-run",)):
            done = self.install(*args)
            self.assertEqual(done.returncode, 1, args)
            self.assertIn("outside the target", done.stderr)
        self.assertEqual(list(self.outside.iterdir()), [])

    def test_linked_pointer_file_leaving_the_target_is_not_appended_to(self):
        victim = self.outside / "notes.md"
        victim.write_text("mine\n", encoding="utf-8")
        self.link(self.target / "CLAUDE.md", victim)
        self.assertEqual(self.install("--adapter", "claude").returncode, 1)
        self.assertEqual(victim.read_text(encoding="utf-8"), "mine\n")

    def test_dangling_link_is_not_written_through(self):
        missing = self.outside / "new.md"
        self.link(self.target / "MUSE.md", missing)
        self.assertEqual(self.install("--adapter", "muse").returncode, 1)
        self.assertFalse(missing.exists())

    def test_link_staying_inside_the_target_still_works(self):
        real = self.target / "AGENTS.md"
        real.write_text("mine\n", encoding="utf-8")
        self.link(self.target / "CLAUDE.md", real)
        self.assertEqual(self.install("--adapter", "claude").returncode, 0)
        self.assertIn("PhaseLock", real.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
