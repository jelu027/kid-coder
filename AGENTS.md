# AGENTS.md

This repository is **kid-coder**: Agent Skills that help kids and teens build
games and apps with a coding agent, or learn to code.

- **Kid sessions:** if the working folder has a `.kid-mode` or `KID_SESSION.md`
  file, or someone asks to start a kid coding session, use the `kid-coder` skill
  (`skills/kid-coder/SKILL.md`) and follow it exactly.
- **Working on this repo:** keep SKILL.md frontmatter to `name` and `description`,
  use only the Python 3 standard library, and run the checks before finishing:

  ```
  python tests/validate_skills.py
  python -m unittest discover -s tests
  ```
