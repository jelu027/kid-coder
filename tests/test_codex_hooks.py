"""codex_hooks.py installs the kid-coder hooks for Codex without touching other hooks."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "skills" / "kid-setup" / "scripts"))

import codex_hooks  # noqa: E402


class CodexHooksTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = Path(self.tmp.name) / "codex home"   # a space, on purpose

    def tearDown(self):
        self.tmp.cleanup()

    def config(self):
        return json.loads((self.home / "hooks.json").read_text(encoding="utf-8"))

    def test_install_adds_all_three_hooks(self):
        codex_hooks.install(self.home)
        hooks = self.config()["hooks"]
        self.assertEqual(set(hooks), {"SessionStart", "UserPromptSubmit", "PreToolUse"})
        pre = hooks["PreToolUse"][0]
        self.assertIn("apply_patch", pre["matcher"])
        self.assertIn("Bash", pre["matcher"])
        self.assertIn("folder_guard.py", pre["hooks"][0]["command"])
        self.assertEqual(sorted(codex_hooks.installed(self.home)), ["PreToolUse", "SessionStart", "UserPromptSubmit"])

    def test_install_is_idempotent(self):
        codex_hooks.install(self.home)
        codex_hooks.install(self.home)
        hooks = self.config()["hooks"]
        self.assertEqual(sum(len(g["hooks"]) for groups in hooks.values() for g in groups), 3)

    def test_keeps_other_hooks(self):
        self.home.mkdir(parents=True)
        mine = {"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "my-linter"}]}],
                          "Stop": [{"hooks": [{"type": "command", "command": "notify-me"}]}]}}
        (self.home / "hooks.json").write_text(json.dumps(mine))
        codex_hooks.install(self.home)
        commands = json.dumps(self.config())
        self.assertIn("my-linter", commands)
        self.assertIn("notify-me", commands)
        codex_hooks.uninstall(self.home)
        after = self.config()
        self.assertIn("my-linter", json.dumps(after))
        self.assertIn("notify-me", json.dumps(after))
        self.assertNotIn("folder_guard", json.dumps(after))
        self.assertEqual(codex_hooks.installed(self.home), [])

    def test_command_runs_the_hook(self):
        """The generated command actually starts the hook (here: quiet outside kid mode)."""
        codex_hooks.install(self.home)
        command = self.config()["hooks"]["UserPromptSubmit"][0]["hooks"][0]["command"]
        project = Path(self.tmp.name) / "proj"
        project.mkdir()
        (project / ".kid-mode").write_text("on\nmode: build\n")
        payload = json.dumps({"hook_event_name": "UserPromptSubmit", "cwd": str(project), "prompt": "hi"})
        result = subprocess.run(command, shell=True, input=payload, capture_output=True, text=True,
                                env={**__import__("os").environ, "CLAUDE_PROJECT_DIR": ""}, timeout=60)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("build mode", result.stdout)

    def test_cli_status(self):
        result = subprocess.run([sys.executable, str(REPO / "skills" / "kid-setup" / "scripts" / "codex_hooks.py"), "status",
                                 "--codex-home", str(self.home)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0)
        self.assertIn("not installed", result.stdout)


if __name__ == "__main__":
    unittest.main()
