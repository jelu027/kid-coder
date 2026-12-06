# Changelog

All notable changes to kid-coder are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed
- Age range widened from 8-13 to 8-18. The age guide, tool picker, scoping,
  idea starters, milestones and world guides gain a 14-18 band (junior-developer
  style: design choices, classes, files, clean-code habits). Content rules now
  scale with age while keeping the same hard limits.

## [0.1.0] - 2026-12-06

First release.

### Added
- `kid-coder` skill: golden rule (kid types, 1-3 line steps, run often, specific
  praise), parent-only session start (nickname and rough age), `KID_SESSION.md`
  session memory, errors as puzzles (two hints, then show the fix), pacing,
  safety rules, and the `PROGRESS.md` parent report.
- References: coaching style, age guide (8-10 and 11-13), error puzzles, full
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
