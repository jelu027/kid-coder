"""Tests for scripts/setup_check.py. Standard library only.

Run: python -m unittest discover -s tests -v
"""

import subprocess
import sys
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import setup_check  # noqa: E402


class SetupCheckTest(unittest.TestCase):
    def test_python_version_check_passes_here(self):
        ok, lines = setup_check.check_python()
        self.assertTrue(ok)
        self.assertTrue(lines[0].startswith(setup_check.OK))

    def test_language_detection(self):
        self.assertTrue(setup_check.language_installed("python"))   # tests run on Python
        self.assertTrue(setup_check.language_installed("web"))
        self.assertIsInstance(setup_check.language_installed("lua"), bool)
        ok, lines = setup_check.check_languages()
        self.assertTrue(ok)
        self.assertIn("Languages ready here", lines[0])

    def test_working_commands_are_real_python3(self):
        for cmd in setup_check.working_python_commands():
            self.assertIn(cmd, ("python3", "python", "py"))

    def test_cli_runs_and_explains(self):
        result = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "setup_check.py")],
            capture_output=True, text=True)
        self.assertIn(result.returncode, (0, 1))
        self.assertIn("kid-coder setup check", result.stdout)
        self.assertIn("Languages ready here", result.stdout)


if __name__ == "__main__":
    unittest.main()
