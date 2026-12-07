# Changelog

## [0.1.0] - 2026-12-06

First release.

- `kid-coder` skill: build mode (the kid designs, the agent builds in small
  playable steps) and learn mode (the kid types every line, the agent coaches),
  levels, a learning path, any programming language, safety rules, session
  memory (`KID_SESSION.md`) and a parent report (`PROGRESS.md`).
- `kid-project-planner`, `kid-start`, `kid-hint` and `kid-done` skills.
- Hooks for Claude Code and Codex: folder guard, kid-mode reminder, session resume.
- A VS Code kid layout (big text, autosave, no AI autocomplete, Ctrl+Shift+B to
  run) that kid-start sets up for the kid's language.
- Parent scripts: `setup_check.py` and `codex_hooks.py`.
