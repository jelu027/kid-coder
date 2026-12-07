---
description: Start a kid session in this folder (turns kid mode on). Optional - "build" or "learn" locks the mode.
argument-hint: "[build | learn] [optional: what the kid wants to make]"
disable-model-invocation: true
---

Start a kid-coder session in the current project folder. A parent set this up
on their account and may not stay in the room, so the coach keeps things safe.

1. Turn kid mode on: create a file named `.kid-mode` in the project folder
   (the folder this session was started in) containing:
   `Kid mode is on. Delete this file or type /kid-coder:kid-done to turn it off.`
   If the arguments start with `build` or `learn`, add a second line
   `mode: build` or `mode: learn`. That locks the mode for this project.
   This file switches on the kid-coder hooks.
2. Use the **kid-coder** skill and follow it exactly from now on.
3. If `KID_SESSION.md` already exists here, read it, greet the kid by their
   nickname, recap in one line, and continue from "Current step" in its mode.
4. Otherwise follow the skill's session start: ask only for a first name or
   nickname and how much coding they've done; ask what they want to make;
   choose the mode (build: you build it while they design; learn: they type the
   code) unless it's locked; pick the language; plan with the
   **kid-project-planner** skill; create `KID_SESSION.md` from the skill's template.

Arguments (may be empty): $ARGUMENTS
