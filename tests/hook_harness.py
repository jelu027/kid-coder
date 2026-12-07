"""Shared test helpers: run a hook script exactly as Claude Code would (JSON on stdin)."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HOOKS = REPO / "skills" / "kid-setup" / "scripts"


def run_hook(script, payload, project):
    env = dict(os.environ)
    env["CLAUDE_PROJECT_DIR"] = str(project)
    result = subprocess.run(
        [sys.executable, str(HOOKS / script)],
        input=json.dumps(payload), capture_output=True, text=True, env=env, timeout=30,
    )
    if result.returncode != 0:
        raise AssertionError(f"{script} exited {result.returncode}: {result.stderr}")
    out = result.stdout.strip()
    return json.loads(out) if out else None


class HookTestCase(unittest.TestCase):
    """Creates a temporary kid project (with .kid-mode) next to an 'outside' folder."""

    script = None

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path(self.tmp.name).resolve()
        self.project = base / "kid-project"
        self.outside = base / "parents-stuff"
        self.project.mkdir()
        self.outside.mkdir()
        (self.project / "game.py").write_text("print('hi')\n")
        (self.outside / "taxes.txt").write_text("important\n")
        (self.project / ".kid-mode").write_text("on\n")

    def tearDown(self):
        self.tmp.cleanup()

    def kid_mode_off(self):
        (self.project / ".kid-mode").unlink()

    def tool(self, tool_name, **tool_input):
        payload = {
            "session_id": "test", "hook_event_name": "PreToolUse",
            "cwd": str(self.project), "tool_name": tool_name, "tool_input": tool_input,
        }
        return run_hook(self.script, payload, self.project)

    def shell(self, command, tool_name="Bash"):
        return self.tool(tool_name, command=command)

    def decision(self, output):
        if output is None:
            return "allow"
        return output["hookSpecificOutput"]["permissionDecision"]

    def assertDecision(self, expected, output, label=""):
        self.assertEqual(self.decision(output), expected, f"{label}: {output}")
