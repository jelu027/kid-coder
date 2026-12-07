#!/usr/bin/env python3
"""session-resume: restore kid mode when a session starts in a kid project folder.

- `.kid-mode` exists: tell Claude kid mode is on and include KID_SESSION.md,
  so coaching continues after a restart, /clear or compaction.
- Only KID_SESSION.md exists (kid mode was turned off with /kid-done): add a
  short note that this is a kid project and how to start again.
"""

import sys

import _common as c

MAX_SESSION_CHARS = 6000


def main():
    try:
        data = c.read_input()
    except ValueError:
        return 0
    project = c.project_dir(data)
    session_file = project / c.SESSION_FILE

    if c.kid_mode_on(project):
        parts = [
            "kid-coder: KID MODE IS ON in this folder. Use the kid-coder skill and follow it "
            "exactly: a child is typing, and a parent may not be in the room. The kid types "
            "every line; give one small step (1-3 lines) at a time; run often; praise "
            "specifically. Never write the kid's code into files. Stay in this folder, no "
            "installs except kid-coder's safe list, no other network use, kid-friendly content only.",
        ]
        if session_file.is_file():
            text = session_file.read_text(encoding="utf-8", errors="replace")
            if len(text) > MAX_SESSION_CHARS:
                text = text[:MAX_SESSION_CHARS] + "\n...(truncated; read the full file)"
            parts.append(f"Current {c.SESSION_FILE} (continue from 'Current step'):\n\n{text}")
        else:
            parts.append(f"No {c.SESSION_FILE} yet: start a new session as the skill describes.")
        c.add_context("SessionStart", "\n\n".join(parts))
    elif session_file.is_file():
        c.add_context("SessionStart",
                      f"kid-coder: this folder has a {c.SESSION_FILE} from an earlier kid "
                      "session, but kid mode is off. To continue, "
                      "type /kid-coder:kid-start.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
