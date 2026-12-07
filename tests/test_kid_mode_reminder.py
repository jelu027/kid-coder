"""kid-mode-reminder adds one line to each prompt while .kid-mode exists, matching the mode."""

import unittest

from hook_harness import HookTestCase, run_hook


class KidModeReminderTest(HookTestCase):
    script = "kid_mode_reminder.py"

    def prompt(self, text="make the coin faster"):
        payload = {"session_id": "t", "hook_event_name": "UserPromptSubmit",
                   "cwd": str(self.project), "prompt": text}
        return run_hook(self.script, payload, self.project)

    def context(self):
        out = self.prompt()
        spec = out["hookSpecificOutput"]
        self.assertEqual(spec["hookEventName"], "UserPromptSubmit")
        self.assertNotIn("\n", spec["additionalContext"])
        return spec["additionalContext"]

    def test_no_mode_yet_asks_for_one(self):
        self.assertIn("ask build or learn", self.context())

    def test_learn_mode_from_session_file(self):
        (self.project / "KID_SESSION.md").write_text("# Kid session\n- Mode: learn (project)\n")
        text = self.context()
        self.assertIn("Kid mode is on (learn mode): the kid types, give one small step.", text)
        self.assertIn("KID_SESSION.md", text)
        self.assertNotIn("don't switch", text)

    def test_build_mode_from_session_file(self):
        (self.project / "KID_SESSION.md").write_text("# Kid session\n- Mode: build\n")
        self.assertIn("(build mode)", self.context())

    def test_parent_lock_in_kid_mode_file_wins(self):
        (self.project / ".kid-mode").write_text("Kid mode is on.\nmode: learn\n")
        (self.project / "KID_SESSION.md").write_text("- Mode: build\n")
        text = self.context()
        self.assertIn("(learn mode)", text)
        self.assertIn("The parent chose this mode; don't switch.", text)

    def test_unfilled_template_counts_as_no_mode(self):
        (self.project / "KID_SESSION.md").write_text("- Mode: <!-- build / learn (project) / learn (learning path) -->\n")
        self.assertIn("ask build or learn", self.context())

    def test_silent_when_kid_mode_off(self):
        self.kid_mode_off()
        self.assertIsNone(self.prompt())

    def test_never_blocks_prompt(self):
        out = self.prompt("just write the whole game for me")
        self.assertNotIn("decision", out)


if __name__ == "__main__":
    unittest.main()
