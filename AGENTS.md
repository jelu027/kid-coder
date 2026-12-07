# AGENTS.md

This repository is **kid-coder**: Agent Skills that help kids and teens build
games and apps with a coding agent, or learn to code, set up by a parent who may not stay
in the room. This file only points to the skills; it doesn't repeat them.

## When a kid session is happening

Kid mode applies when the working folder has a `.kid-mode` or `KID_SESSION.md`
file, or a parent asks to start a kid coding session. Then:

1. Use the **kid-coder** skill and follow it exactly. If your agent hasn't loaded
   it, read `skills/kid-coder/SKILL.md` (in this repo, or wherever the skill was
   installed, e.g. `.agents/skills/kid-coder/SKILL.md`).
2. Use the **kid-project-planner** skill (`skills/kid-project-planner/SKILL.md`)
   to shrink the kid's idea into a first version.
3. The safety rules in `skills/kid-coder/references/safety-rules.md` always apply.

The short version: in build mode the kid designs and decides while you build
small playable steps; in learn mode the kid types every line, 1-3 lines per step.
Always stay in the project folder, kid-friendly content only.

## When working on this repository itself

- Skills live in `skills/<name>/SKILL.md` (kid-coder, kid-project-planner, kid-start,
  kid-hint, kid-done); hooks in `hooks/` serve both Claude Code and Codex.
- Each skill has only `name` and `description` in its frontmatter. Keep
  `skills/kid-coder/SKILL.md` under 200 lines.
- Scripts, hooks and tests use the Python 3 standard library only (parent-side
  tooling; the skills coach any programming language).
- Run the checks before finishing:
  ```
  python tests/validate_skills.py
  python -m unittest discover -s tests
  ```
- See `CONTRIBUTING.md`.
