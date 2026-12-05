#!/usr/bin/env python3
"""kid-mode-reminder: while .kid-mode exists, add a one-line reminder to every prompt."""

import sys

import _common as c


def main():
    try:
        data = c.read_input()
    except ValueError:
        return 0
    project = c.project_dir(data)
    if c.kid_mode_on(project):
        reminder = c.REMINDER
        if (project / c.SESSION_FILE).is_file():
            reminder += f" Re-read {c.SESSION_FILE} if unsure where you are."
        c.add_context("UserPromptSubmit", reminder)
    return 0


if __name__ == "__main__":
    sys.exit(main())
