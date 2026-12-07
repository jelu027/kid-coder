---
name: kid-setup
description: Gets a computer ready for kid-coder, run once by a parent. Checks for Python 3 (the kid-coder safety hooks need it), offers to install it with the parent's permission, sets up the kid-coder hooks for Codex, and reports which programming languages are ready. Use only when the user invokes kid-setup or asks to set up or check kid-coder.
---

# Set up kid-coder

You're talking to a **parent**, not a kid. Explain each step in one plain
sentence, and ask before installing anything.

## 1. Python 3 (for the safety hooks)

Check which command works and is version 3.8 or newer: `python3 --version`,
`python --version`, then `py --version` on Windows. On Windows, `python3` can be
a Microsoft Store shortcut that prints an error instead of a version: treat that
as "not installed".

If none works, say: "kid-coder's safety hooks need Python 3, which isn't on this
computer yet. May I install it?" Only after a yes:

- **Windows:** `winget install --id Python.Python.3.12 -e --accept-package-agreements --accept-source-agreements`
- **macOS:** `brew install python` if `brew --version` works. Otherwise ask the
  parent to install it from https://www.python.org/downloads/ and tell you when
  it's done.
- **Linux:** `sudo apt install -y python3` (or `sudo dnf install -y python3`).

Then check again. A new install may need a fresh terminal (or restarting this
app) before the command is found; if so, say so and stop until they're back.
If the parent says no, explain that the coaching still works, but without the
hooks that enforce the project-folder rule.

## 2. The hooks

- **Claude Code:** the hooks come with the kid-coder plugin. If kid-coder was
  installed without the plugin, suggest `/plugin marketplace add claudy027/kid-coder`
  then `/plugin install kid-coder@kid-coder`.
- **Codex:** run this skill's installer with the working Python:
  `<python> scripts/codex_hooks.py install` (the path is relative to this skill's
  folder). It adds three hooks to `~/.codex/hooks.json` and keeps any others.
  Tell the parent: "The next time Codex starts, it will ask you to review the new
  hooks. Trust the three kid-coder ones."

## 3. Languages

Check which languages are installed: `node --version`, `java -version`,
`dotnet --version`, `g++ --version`, `go version`, `rustc --version`,
`ruby --version`, `lua -v`. Report what's ready. Don't install languages unless
the parent asks for one.

## 4. Summary

Tell the parent in a few lines: Python (ready / installed / skipped), hooks
(ready / need trusting in Codex / not installed), languages ready, and how to
start: run kid-start from the project folder (from the kid-coder plugin in Claude
Code, `$kid-start` in Codex).
