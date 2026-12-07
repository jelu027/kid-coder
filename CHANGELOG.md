# Changelog

## [0.1.0] - 2026-12-06

First release.

- `kid-coder` skill: build mode (the kid designs, the agent builds in small
  playable steps) and learn mode (the kid types every line, the agent coaches),
  levels, a learning path, any programming language, safety rules, session
  memory (`KID_SESSION.md`) and a parent report (`PROGRESS.md`).
- `kid-project-planner`, `kid-start`, `kid-hint`, `kid-done` and `kid-setup` skills.
- Hooks for Claude Code and Codex: folder guard, kid-mode reminder, session resume.
- `kid-setup` skill: checks for Python 3 and offers to install it, sets up the
  hooks (including for Codex), and reports which languages are installed.
- Works in Claude and ChatGPT chat: upload-ready `kid-coder.zip` and
  `kid-project-planner.zip` are attached to each release.
