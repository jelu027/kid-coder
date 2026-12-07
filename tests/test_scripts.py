"""Tests for scripts/, the starter files, and template sync. Standard library only.

Run: python -m unittest discover -s tests -v
"""

import ast
import filecmp
import json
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
        for kind, name in new_project.KINDS.items():
            with self.subTest(kind=kind):
                self.assertTrue((new_project.STARTERS / kind / name).is_file())

    def test_python_starters_compile(self):
        for path in new_project.STARTERS.rglob("*.py"):
            with self.subTest(path=str(path)):
                ast.parse(path.read_text(encoding="utf-8"))

    def test_starters_need_no_network_or_installs(self):
        banned = ("http://", "https://", "import requests", "import pygame",
                  "urllib", "fetch(", "<script src")
        for path in new_project.STARTERS.rglob("*"):
            if not path.is_file():
                continue
            text = path.read_text(encoding="utf-8")
            for word in banned:
                with self.subTest(path=str(path), word=word):
                    self.assertNotIn(word, text)

    def test_vscode_settings_turn_off_ai_autocomplete(self):
        settings = json.loads((new_project.TEMPLATES / "vscode" / "settings.json").read_text(encoding="utf-8"))
        self.assertFalse(settings["editor.inlineSuggest.enabled"])
        self.assertEqual(settings["github.copilot.enable"], {"*": False})
        self.assertEqual(settings["files.autoSave"], "afterDelay")


class NewProjectTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.where = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def make(self, name, kind="python"):
        return new_project.create_project(name, kind, self.where, python_cmd="python3")

    def test_folder_name_is_made_safe(self):
        self.assertEqual(new_project.safe_folder_name("Space Zapper!"), "space-zapper")
        self.assertEqual(new_project.safe_folder_name("../../etc"), "etc")
        self.assertEqual(new_project.safe_folder_name("!!!"), "")

    def test_creates_each_kind_with_kid_layout(self):
        for kind, main in new_project.KINDS.items():
            with self.subTest(kind=kind):
                folder, starter = self.make(f"my-{kind}", kind)
                self.assertEqual(starter.name, main)
                self.assertEqual(folder.parent, self.where.resolve())
                tasks = json.loads((folder / ".vscode" / "tasks.json").read_text(encoding="utf-8"))
                task = tasks["tasks"][0]
                self.assertEqual(task["group"], {"kind": "build", "isDefault": True})
                self.assertIn(main, task["args"] + task.get("windows", {}).get("args", []))
                self.assertTrue((folder / ".vscode" / "settings.json").is_file())

    def test_python_task_uses_given_command(self):
        folder, _ = self.make("quiz")
        task = json.loads((folder / ".vscode" / "tasks.json").read_text(encoding="utf-8"))["tasks"][0]
        self.assertEqual(task["command"], "python3")
        self.assertEqual(task["args"], ["main.py"])

    def test_path_tricks_stay_inside_where(self):
        folder, _ = self.make("../../escape")
        self.assertEqual(folder.parent, self.where.resolve())

    def test_never_overwrites(self):
        self.make("castle")
        with self.assertRaises(ValueError):
            self.make("castle")

    def test_rejects_unknown_kind_and_empty_name(self):
        with self.assertRaises(ValueError):
            self.make("x", "games")
        with self.assertRaises(ValueError):
            self.make("???")

    def test_cli_runs(self):
        result = subprocess.run(
            [sys.executable, str(REPO / "scripts" / "new_project.py"), "My Quiz",
             "--kind", "web", "--where", str(self.where)],
            capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Created", result.stdout)
        self.assertTrue((self.where / "my-quiz" / "index.html").is_file())
        self.assertTrue((self.where / "my-quiz" / ".vscode" / "tasks.json").is_file())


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
