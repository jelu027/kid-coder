# Contributing

Thanks for helping kids build and learn! Ideas, better wording and reports from
real sessions are all welcome.

## Keep these true

- **Learn mode:** the kid types every line. **Build mode:** the kid decides.
- Everything a session needs lives in `skills/`, with only `name` and
  `description` in each SKILL.md frontmatter and links that stay inside the skill.
  Keep `skills/kid-coder/SKILL.md` under 200 lines.
- Claude Code and Codex must keep working the same. The hook scripts live in
  `skills/kid-setup/scripts/` and serve both (`hooks/hooks.json` wires them into Claude Code).
- Scripts, hooks and tests use the Python 3 standard library only and run on
  Windows, macOS and Linux.
- Kid-friendly examples only, and nothing that collects or sends personal data.
  Never put real children's details in issues, examples or tests.

## Before a pull request

```
python tests/validate_skills.py
python -m unittest discover -s tests
```

If you changed skill text, run the relevant [evals](evals/README.md) in Claude
Code and Codex and mention the results.

## Releasing

Update CHANGELOG.md, then push a version tag:

```
git tag v0.1.0
git push origin v0.1.0
```

The release workflow checks the skills and publishes the release with the chat
zips (`scripts/build_zips.py`) attached.
