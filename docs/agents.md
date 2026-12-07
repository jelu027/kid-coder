# Installing kid-coder in Claude Code and Codex

kid-coder supports **Claude Code** and **OpenAI Codex**. Its core is two
[Agent Skills](https://agentskills.io/specification): `skills/kid-coder` and
`skills/kid-project-planner`. Claude Code can also add an optional plugin with
commands and a safety hook.

The paths below come from each tool's own documentation (checked December 2026).
If a path doesn't work, check the tool's docs: they change quickly.

## Claude Code

**Plugin (recommended: adds the commands and the folder hook):**

```
/plugin marketplace add claudy027/kid-coder
/plugin install kid-coder@kid-coder
```

From a terminal: `claude plugin marketplace add claudy027/kid-coder` then
`claude plugin install kid-coder@kid-coder`.

- Start a session with `/kid-coder:kid-start` (add `build` or `learn` to lock a
  mode). `/kid-coder:kid-hint` gives the next hint, and `/kid-coder:kid-done`
  writes the parent report and turns kid mode off.
- The hooks need Python 3 (`python3`, `python` or `py`) and run through Git Bash
  on Windows. Run `scripts/setup_check.py` to check.
- Works in the Claude Code CLI, the desktop app and the VS Code extension.

**Skills only (no commands or hooks):**

```
npx skills add claudy027/kid-coder -a claude-code        # this project
npx skills add claudy027/kid-coder -a claude-code -g     # all your projects
```

Or copy the two skill folders to `.claude/skills/` (project) or
`~/.claude/skills/` (user).

## OpenAI Codex

```
npx skills add claudy027/kid-coder -a codex              # this project
npx skills add claudy027/kid-coder -a codex -g           # all your projects
```

Or copy the two skill folders to `.agents/skills/` in the project, or
`~/.agents/skills/` for your user.

- Start with: "Let's start a kid coding session."
- Works in the Codex CLI and the Codex extension for VS Code.
- Codex gets the full coaching (both modes, the planner, levels, language cards,
  session memory and the parent report) and follows the safety rules from the
  skill's instructions. The commands and the folder hook are Claude Code only.
- For kid sessions, keep Codex's approval settings so it asks before running
  commands or editing files outside the project folder.

`npx` needs [Node.js](https://nodejs.org) on your computer. Your kid's projects don't.

## The kid layout (VS Code)

Projects made with `scripts/new_project.py` include a `.vscode` folder so your
kid sees one screen: the code on the left, the coach on the right, output
underneath.

- **Run:** Ctrl+Shift+B (Cmd+Shift+B on a Mac) runs the program, in any
  supported language. It's a plain VS Code task, so it needs no extensions.
- **Calm editor:** big text, autosave, no minimap or breadcrumbs, and no AI
  autocomplete (inline suggestions and Copilot off), so in learn mode the kid
  really types every line.
- **Coach on the right:** open the Claude Code or Codex extension's panel there.
  Claude Code or Codex in a terminal works too: drag the terminal panel to the right.
- **Trust the folder** when VS Code asks, or the run key won't work.

`python3 scripts/new_project.py my-project --lang <language> --open` creates the
project and opens it in VS Code in one go. Languages: `python`,
`python-window`, `python-turtle`, `web`, `javascript`, `java`, `csharp`, `cpp`,
`go`, `rust`, `ruby`, `lua`. The language must already be installed.

## Feature matrix

| Feature | Claude Code + plugin | Codex |
|---|:-:|:-:|
| Build mode and learn mode, planner, levels, language cards | ✅ | ✅ |
| Session memory `KID_SESSION.md`, parent report `PROGRESS.md` | ✅ | ✅ |
| Safety rules (folder, content, privacy, feelings) in the instructions | ✅ | ✅ |
| `/kid-start`, `/kid-hint`, `/kid-done` commands | ✅ | say it in words |
| folder-guard hook (blocks writes and deletes outside the project) | ✅ enforced | instructions only |
| Kid-mode reminder on every message | ✅ | re-reads `KID_SESSION.md` |
| Resume kid mode after a restart or compaction | ✅ | re-reads `KID_SESSION.md` |

## Other tools

The skills follow the open Agent Skills standard, so other tools that support it
(for example Gemini CLI, Cursor, GitHub Copilot or OpenCode) may work with
`npx skills add claudy027/kid-coder -a <tool>`. They aren't tested or supported
yet. If you try one, please share how it went in an issue.

## Checked layouts

CI checks that the skills install cleanly into:

- Claude Code: `.claude/skills/kid-coder/`, `.claude/skills/kid-project-planner/`
- Codex: `.agents/skills/kid-coder/`, `.agents/skills/kid-project-planner/`

Each installed skill folder is self-contained: every link in it points inside
the same folder.
