"""kid-mode-reminder adds one line to each prompt while .kid-mode exists."""

import unittest

from hook_harness import HookTestCase, run_hook


class KidModeReminderTest(HookTestCase):
    script = "kid_mode_reminder.py"

    def prompt(self, text="make the turtle jump"):
        payload = {"session_id": "t", "hook_event_name": "UserPromptSubmit",
                   "cwd": str(self.project), "prompt": text}
        return run_hook(self.script, payload, self.project)

    def test_reminds_when_kid_mode_on(self):
        out = self.prompt()
        spec = out["hookSpecificOutput"]
        self.assertEqual(spec["hookEventName"], "UserPromptSubmit")
        self.assertIn("Kid mode is on: the kid types, give one small step.", spec["additionalContext"])
        self.assertNotIn("\n", spec["additionalContext"])

    def test_mentions_session_file_when_present(self):
        (self.project / "KID_SESSION.md").write_text("# Kid session\n")
        self.assertIn("KID_SESSION.md", self.prompt()["hookSpecificOutput"]["additionalContext"])

    def test_silent_when_kid_mode_off(self):
        self.kid_mode_off()
        self.assertIsNone(self.prompt())

    def test_never_blocks_prompt(self):
        out = self.prompt("just write the whole game for me")
        self.assertNotIn("decision", out)


if __name__ == "__main__":
    unittest.main()
