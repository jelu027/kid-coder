---
name: kid-start
description: Starts a kid-coder session in the current project folder and turns kid mode on. Use only when the user explicitly invokes kid-start or asks to start a kid coding session. Optional argument build or learn locks the mode for this project.
---

# Start a kid session

A parent set this up on their account and may not stay in the room, so you
keep things safe.

1. **Turn kid mode on.** Create a file named `.kid-mode` in the project folder
   (the folder this session was started in) containing:

   ```
   Kid mode is on. Delete this file, or use kid-done, to turn it off.
   ```

   If the request included `build` or `learn` (for example "kid-start learn"),
   add a second line `mode: build` or `mode: learn`. That locks the mode for this
   project. This file also switches on the kid-coder hooks where they're installed.
2. **Use the kid-coder skill** and follow it exactly from now on.
3. **Kid layout:** if they're using VS Code and the project has no `.vscode`
   folder, set it up from [kid-layout.md](references/kid-layout.md) once the
   language is chosen.
4. If `KID_SESSION.md` already exists here, read it, greet the kid by their
   nickname, recap in one line, and continue from "Current step" in its mode.
5. Otherwise follow the kid-coder skill's session start: ask only for a first
   name or nickname and how much coding they've done; ask what they want to
   make; choose the mode (build: you build it while they design; learn: they
   type the code) unless it's locked; pick the language; plan with the
   **kid-project-planner** skill; create `KID_SESSION.md` from the kid-coder
   skill's template.
