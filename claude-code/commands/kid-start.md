---
description: Start a kid coding session in this folder (turns kid mode on)
argument-hint: "[optional: what the kid wants to make]"
disable-model-invocation: true
---

Start a kid-coder session in the current project folder. A parent is sitting
with their child, on the parent's own account.

1. Turn kid mode on: create a file named `.kid-mode` in the project folder
   (the folder this session was started in) containing one line:
   `Kid mode is on. Delete this file or type /kid-coder:kid-done to turn it off.`
   This file switches on the kid-coder safety hooks.
2. Use the **kid-coder** skill and follow it exactly from now on.
3. If `KID_SESSION.md` already exists here, read it, greet the kid by their
   nickname, recap in one line, and continue from "Current step".
4. Otherwise follow the skill's session start: ask the **parent** only for the
   child's first name or nickname and how much coding they've done. Then ask the kid what they want
   to make, plan it with the **kid-project-planner** skill, and create
   `KID_SESSION.md` from the skill's template.
5. Remember the golden rule: the kid types every line; give one small step at a time.

Idea from the parent or kid (may be empty): $ARGUMENTS
