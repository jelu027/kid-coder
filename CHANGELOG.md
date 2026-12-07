# Changelog

All notable changes to kid-coder are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed
- Claude Code and Codex now work the same. The commands became skills
  (`kid-start`, `kid-hint`, `kid-done`: `/kid-coder:kid-start` in Claude Code,
  `$kid-start` in Codex). The hooks moved to `hooks/` and also run in Codex via
  `scripts/codex_hooks.py install`; the folder guard understands Codex's
  `apply_patch` edits and list-form shell commands.
- Officially supports Claude Code and Codex for now. Docs and install steps cover
  those two; other Agent Skills tools may work but aren't tested. `GEMINI.md` removed.

### Added
- Build mode: kids can build games and apps with the AI. The kid designs,
  decides and tests; the agent builds one small playable change at a time,
  explains each change in a sentence, and offers optional "peek inside" moments.
  Learn mode (the kid types every line) is unchanged. Kids choose the mode and can
  switch; parents can lock one with `/kid-coder:kid-start build|learn` or a
  `mode:` line in `.kid-mode`. Hooks, templates, report and commands follow the mode.

### Removed
- The install restrictions (install-guard, the safe-libraries list, `allow:` lines)
  and the network restrictions (network-guard, the "no web" rule). The only
  restriction left is the project folder, enforced by folder-guard in Claude Code.
  Content, privacy and feelings rules are unchanged.

### Changed
- Any programming language: the coach asks which language the kid wants and
  coaches in it. New language cards (`references/languages/`) for Python,
  JavaScript, Java, C#, C++, Go, Rust, Ruby and Lua cover install checks, run
  commands, basics, beginner errors and first projects; other languages follow
  the same pattern. Concept guides, the learning path, tools, levels and the
  planner are language-neutral.
- `new_project.py --lang` creates starters and Ctrl+Shift+B run tasks for every
  card's language (compiled languages build and run in one go), and
  `setup_check.py` lists which languages are installed.
- install-guard also blocks other languages' package managers (cargo add,
  go get, NuGet, gem, luarocks, vcpkg...) while letting run and build commands through.
- The skill is about learning to code in general, not mostly games. The three
  "worlds" are replaced by `references/tools.md` (terminal Python, tkinter
  windows, turtle, HTML/CSS/JavaScript, files, safe-list libraries) and a
  step-by-step `references/learning-path.md` for kids who want to "just learn".
- New concept guides: strings, lists and dictionaries, functions, files,
  classes, algorithms. Examples across the skills now use everyday programs
  (quizzes, calculators, timers, web pages) as well as games.
- The planner treats every kind of project equally, with a broader idea list.
- Kid layout: `new_project.py` now makes `python`, `window`, `web` or `turtle`
  projects with a `.vscode` folder (big text, autosave, no AI autocomplete,
  Ctrl+Shift+B to run), and `--open` opens them in VS Code or Cursor. The coach
  creates empty files and runs programs so the kid can focus on the code.
- Coaching now adapts to three experience levels (Starter, Explorer, Builder)
  instead of age. The coach asks the parent how much coding the kid has done,
  never their age, and adjusts as it goes. `references/age-guide.md` is now
  `references/levels-guide.md`.
- Added the Builder level (junior-developer style: design choices, classes,
  files, clean-code habits) across the tool picker, scoping, idea starters,
  milestones and world guides.
- Content rules apply the same hard limits for everyone.
- kid-coder no longer assumes a parent is in the room. Safe actions go ahead
  without a prompt and unsafe ones are blocked; anything blocked, and any
  "worth a chat" moment, is written into PROGRESS.md for the parent.
- Installs: well-known kid-friendly libraries on the new safe list
  (`references/safe-libraries.md`: pygame, pgzero, arcade, phaser, p5, three...)
  install automatically; everything else is blocked. Parents can extend the list
  with `allow:` lines in `.kid-mode`. install-guard now allows or blocks instead
  of asking.

## [0.1.0] - 2026-12-06

First release.

### Added
- `kid-coder` skill: golden rule (kid types, 1-3 line steps, run often, specific
  praise), parent-only session start (nickname only), `KID_SESSION.md`
  session memory, errors as puzzles (two hints, then show the fix), pacing,
  safety rules, and the `PROGRESS.md` parent report.
- References: coaching style, a guide for adapting to the kid, error puzzles, full
  safety rules, concept guides (foundations, decisions, repeating, events,
  state, randomness, coordinates, debugging), and three worlds (games, art and
  animation, stories and adventures) using only Python 3 or a plain browser.
- `kid-project-planner` skill: scoping, runnable milestones, tool picker, idea starters.
- Templates and starter files for each world.
- `scripts/setup_check.py` and `scripts/new_project.py` (Python standard library only).
- Optional Claude Code plugin: `/kid-start`, `/kid-hint`, `/kid-done` commands and
  folder, install and network guards, kid-mode reminder and session-resume hooks,
  with tests.
- `AGENTS.md` and `GEMINI.md` adapters, docs for each agent, safety, privacy,
  examples, evals, and CI.
