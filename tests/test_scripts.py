"""Tests for scripts/, the starter files, and template sync. Standard library only.

Run: python -m unittest discover -s tests -v
"""

import ast
import filecmp
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import new_project  # noqa: E402
import setup_check  # noqa: E402


class TemplateSyncTest(unittest.TestCase):
    """templates/ must match the copies the skill ships in its assets/ folder."""

    def test_session_templates_match_skill_assets(self):
        for name in ("KID_SESSION.md", "PROGRESS.md"):
            with self.subTest(name=name):
                self.assertTrue(
                    filecmp.cmp(REPO / "templates" / name,
                                REPO / "skills" / "kid-coder" / "assets" / name,
                                shallow=False),
                    f"templates/{name} and skills/kid-coder/assets/{name} differ")


class StarterFilesTest(unittest.TestCase):
    def test_every_starter_exists(self):
        for (world, _tool), name in new_project.STARTER_FILES.items():
            with self.subTest(world=world, name=name):
                self.assertTrue((new_project.STARTERS / world / name).is_file())

    def test_python_starters_compile(self):
        for path in new_project.STARTERS.rglob("*.py"):
            with self.subTest(path=path.name):
                ast.parse(path.read_text(encoding="utf-8"))

    def test_starters_need_no_network_or_installs(self):
        banned = ("http://", "https://", "import requests", "import pygame",
                  "urllib", "fetch(", "<script src")
        allowed_comment = "python.org"
        for path in new_project.STARTERS.rglob("*"):
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            for word in banned:
                with self.subTest(path=path.name, word=word):
                    self.assertTrue(word not in text or allowed_comment in text,
                                    f"{path.name} contains {word!r}")


class NewProjectTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.where = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_folder_name_is_made_safe(self):
        self.assertEqual(new_project.safe_folder_name("Space Zapper!"), "space-zapper")
        self.assertEqual(new_project.safe_folder_name("../../etc"), "etc")
        self.assertEqual(new_project.safe_folder_name("!!!"), "")

    def test_creates_each_world_and_tool(self):
        for world in ("games", "art", "stories"):
            for tool in ("python", "html"):
                with self.subTest(world=world, tool=tool):
                    folder, starter = new_project.create_project(
                        f"{world}-{tool}", world, tool, self.where)
                    self.assertTrue(starter.is_file())
                    self.assertEqual(folder.parent, self.where.resolve())

    def test_path_tricks_stay_inside_where(self):
        folder, _ = new_project.create_project("../../escape", "games", "python", self.where)
        self.assertEqual(folder.parent, self.where.resolve())

    def test_never_overwrites(self):
        new_project.create_project("castle", "stories", "python", self.where)
        with self.assertRaises(ValueError):
            new_project.create_project("castle", "stories", "python", self.where)

    def test_rejects_unknown_world_and_empty_name(self):
        with self.assertRaises(ValueError):
            new_project.create_project("x", "space", "python", self.where)
        with self.assertRaises(ValueError):
            new_project.create_project("???", "games", "python", self.where)

    def test_cli_runs(self):
        result = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "new_project.py"), "My Game",
             "--world", "games", "--where", str(self.where)],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Created", result.stdout)
        self.assertTrue((self.where / "my-game" / "guess_game.py").is_file())


class SetupCheckTest(unittest.TestCase):
    def test_python_version_check_passes_here(self):
        ok, lines = setup_check.check_python()
        self.assertTrue(ok)
        self.assertTrue(lines[0].startswith(setup_check.OK))

    def test_working_commands_are_real_python3(self):
        for cmd in setup_check.working_python_commands():
            self.assertIn(cmd, ("python3", "python", "py"))

    def test_cli_runs_and_explains(self):
        result = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "setup_check.py")],
            capture_output=True, text=True)
        self.assertIn(result.returncode, (0, 1))
        self.assertIn("kid-coder setup check", result.stdout)
        self.assertIn("Browser projects", result.stdout)


if __name__ == "__main__":
    unittest.main()
