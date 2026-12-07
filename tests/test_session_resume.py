"""session-resume restores kid mode when a session starts in a kid project folder."""

import unittest

from hook_harness import HookTestCase, run_hook


class SessionResumeTest(HookTestCase):
    script = "session_resume.py"

    def start(self, source="startup"):
        payload = {"session_id": "t", "hook_event_name": "SessionStart",
                   "cwd": str(self.project), "source": source}
        return run_hook(self.script, payload, self.project)

    def context(self, out):
        self.assertEqual(out["hookSpecificOutput"]["hookEventName"], "SessionStart")
        return out["hookSpecificOutput"]["additionalContext"]

    def test_restores_kid_mode_with_session_file(self):
        (self.project / "KID_SESSION.md").write_text(
            "# Kid session\n- Nickname: Biscuit\n## Current step\nMilestone 2: arrow keys\n")
        for source in ("startup", "resume", "clear", "compact"):
            with self.subTest(source=source):
                text = self.context(self.start(source))
                self.assertIn("KID MODE IS ON", text)
                self.assertIn("kid-coder skill", text)
                self.assertIn("Milestone 2: arrow keys", text)

    def test_mode_specific_instructions(self):
        (self.project / "KID_SESSION.md").write_text("- Mode: build\n")
        text = self.context(self.start())
        self.assertIn("Mode: build", text)
        self.assertNotIn("Never write the kid's code", text)
        (self.project / "KID_SESSION.md").write_text("- Mode: learn (learning path)\n")
        text = self.context(self.start())
        self.assertIn("Mode: learn", text)
        self.assertIn("Never write the kid's code into files", text)

    def test_parent_locked_mode(self):
        (self.project / ".kid-mode").write_text("on\nmode: build\n")
        text = self.context(self.start())
        self.assertIn("Mode: build", text)
        self.assertIn("don't switch", text)

    def test_kid_mode_without_session_file(self):
        text = self.context(self.start())
        self.assertIn("KID MODE IS ON", text)
        self.assertIn("No KID_SESSION.md yet", text)
        self.assertIn("No mode chosen yet", text)

    def test_long_session_file_is_truncated(self):
        (self.project / "KID_SESSION.md").write_text("x" * 20000)
        text = self.context(self.start())
        self.assertLess(len(text), 9500)  # Claude Code caps context at 10,000 characters
        self.assertIn("truncated", text)

    def test_hint_when_kid_mode_was_turned_off(self):
        self.kid_mode_off()
        (self.project / "KID_SESSION.md").write_text("# Kid session\n")
        text = self.context(self.start())
        self.assertIn("kid mode is off", text)
        self.assertIn("/kid-coder:kid-start", text)

    def test_silent_in_normal_folders(self):
        self.kid_mode_off()
        self.assertIsNone(self.start())


if __name__ == "__main__":
    unittest.main()
