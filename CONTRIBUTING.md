# Contributing to kid-coder

Thanks for helping kids learn to code! Contributions of all sizes are welcome:
better explanations, new concept guides, fixes for a specific agent, more evals,
or reports of something that didn't work with your child.

## Ground rules

kid-coder is used by children (with a parent). Every change must keep these true:

1. **The kid types every line.** The agent coaches; it never writes the kid's program.
2. **Portable first.** Everything a session needs lives in `skills/` and works
   in any agent that supports Agent Skills. Agent-specific extras (like the
   Claude Code hooks in `claude-code/`) are optional add-ons.
3. **Any language, nothing extra to start.** Projects use the kid's chosen language
   with its built-in library, or a plain browser. Libraries come only from the safe list
   (`skills/kid-coder/references/safe-libraries.md`), and adding one needs a good reason.
4. **No dependencies.** Parent-side scripts, hooks and tests use the Python 3
   standard library only, and run on macOS, Linux and Windows. No bash-only
   scripts. (This is tooling; kids can learn any language.)
5. **New languages** get a card in `skills/kid-coder/references/languages/`
   (install check, run command, basics, beginner errors, first projects), a
   starter in `templates/starter-files/<lang>/`, and a run task in
   `scripts/new_project.py`.
6. **Safety rules live in the skill text**, not only in hooks.
7. **Privacy.** Never add anything that collects or sends data.

## Writing style for skill content

- Kid-facing words: short sentences, everyday analogies, encouraging, never
  making a kid feel slow. Specific praise, not constant praise.
- Kid-friendly examples only.
- The agent is a coding helper, not a friend or a person.
- Don't name agent-specific tools in skills ("run the program", not a tool name).
- Use relative links that stay inside the skill folder.
- Keep `skills/kid-coder/SKILL.md` under 200 lines; put detail in `references/`.
- Frontmatter: only `name` and `description`.

## Project layout

```
skills/              the portable core (Agent Skills)
templates/           session templates (mirroring skills/kid-coder/assets/), starter files, VS Code kid layout
scripts/             parent helpers: setup_check.py, new_project.py
claude-code/         optional Claude Code commands and hooks
.claude-plugin/      Claude Code plugin + marketplace manifests
tests/               validator and unit tests (unittest)
evals/               hand-run behaviour tests
docs/, examples/     documentation
```

## Checks

Run before opening a pull request:

```
python tests/validate_skills.py
python -m unittest discover -s tests
```

If you changed skill text, run the relevant [evals](evals/README.md) in at least
two agents and note the results in your pull request.

If you changed a hook, add test cases for both what it must block and what it
must allow.

## Pull requests

- One topic per pull request.
- Describe what changed and why, and which agents you tried it in.
- Never include real children's names, photos or personal details in issues,
  examples or test data.
