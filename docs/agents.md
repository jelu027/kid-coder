# Installing kid-coder in Claude Code and Codex

kid-coder works the same in **Claude Code** and **OpenAI Codex**: the same five
skills, the same commands and the same hooks.

| Part | What it does |
|---|---|
| `kid-coder` skill | The coach: build mode, learn mode, levels, language cards, safety rules |
| `kid-project-planner` skill | Shrinks any idea into a first version that works today |
| `kid-start`, `kid-hint`, `kid-done` skills | Start a session (and lock a mode), give the next hint, end with a parent report |
| Hooks (`hooks/`) | folder guard, kid-mode reminder on every message, resume kid mode after a restart |

The paths below come from each tool's own documentation (checked December 2026).
If a path doesn't work, check the tool's docs: they change quickly.

## Claude Code

Install the plugin. It brings the skills and the hooks:

```
/plugin marketplace add claudy027/kid-coder
/plugin install kid-coder@kid-coder
```

From a terminal: `claude plugin marketplace add claudy027/kid-coder` then
`claude plugin install kid-coder@kid-coder`.

- Start: `/kid-coder:kid-start` (or `/kid-coder:kid-start build` / `learn` to
  lock a mode). Hint: `/kid-coder:kid-hint`. End: `/kid-coder:kid-done`.
- Works in the Claude Code CLI, the desktop app and the VS Code extension.

## Codex

Two steps: the skills, then the hooks.

```
npx skills add claudy027/kid-coder -a codex -g      # the five skills, for all projects
python3 scripts/codex_hooks.py install               # the hooks (Windows: python scripts\codex_hooks.py install)
```

Run the second command from a copy of this repository
(`git clone https://github.com/claudy027/kid-coder`). It adds the kid-coder
hooks to `~/.codex/hooks.json` and keeps any hooks you already have. The next
time you start Codex, it asks you to review the new hooks: trust the three
kid-coder ones. `codex_hooks.py status` shows whether they're installed, and
`codex_hooks.py uninstall` removes them.

- Start: `$kid-start` (or `$kid-start build` / `learn` to lock a mode). Hint:
  `$kid-hint`. End: `$kid-done`. Plain words work too: "Let's start a kid
  coding session."
- Works in the Codex CLI and the Codex extension for VS Code.
- Skills can also go into one project only: `npx skills add claudy027/kid-coder -a codex`
  inside the project folder (they land in `.agents/skills/`).

## For both

- The hooks need Python 3 (`python3`, `python` or `py`); `scripts/setup_check.py`
  checks it. They act only while a `.kid-mode` file is in the project folder
  (kid-start creates it, kid-done removes it), so they never get in the way of
  your normal work.
- `npx` needs [Node.js](https://nodejs.org) on your computer. Your kid's projects don't.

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
  Either one in a terminal works too: drag the terminal panel to the right.
- **Trust the folder** when VS Code asks, or the run key won't work.

`python3 scripts/new_project.py my-project --lang <language> --open` creates the
project and opens it in VS Code in one go. Languages: `python`,
`python-window`, `python-turtle`, `web`, `javascript`, `java`, `csharp`, `cpp`,
`go`, `rust`, `ruby`, `lua`. The language must already be installed.

## Feature matrix

| Feature | Claude Code | Codex |
|---|:-:|:-:|
| Build mode and learn mode, planner, levels, language cards | ✅ | ✅ |
| Session memory `KID_SESSION.md`, parent report `PROGRESS.md` | ✅ | ✅ |
| Safety rules (folder, content, privacy, feelings) | ✅ | ✅ |
| kid-start / kid-hint / kid-done | ✅ `/kid-coder:kid-start` | ✅ `$kid-start` |
| folder-guard hook (blocks writes and deletes outside the project) | ✅ | ✅ |
| Kid-mode reminder on every message (follows the mode) | ✅ | ✅ |
| Resume kid mode after a restart | ✅ | ✅ |
| Kid layout in VS Code | ✅ | ✅ |

The folder guard understands both tools' formats: Claude Code's Write/Edit
tools and Codex's `apply_patch` edits, and shell commands given as text or as
a list.

## Other tools

The skills follow the open Agent Skills standard, so other tools that support it
(for example Gemini CLI, Cursor, GitHub Copilot or OpenCode) may work with
`npx skills add claudy027/kid-coder -a <tool>`, without the hooks. They aren't
tested or supported yet. If you try one, please share how it went in an issue.

## Checked layouts

CI checks that the skills install cleanly into:

- Claude Code: `.claude/skills/<skill>/`
- Codex: `.agents/skills/<skill>/`

Each installed skill folder is self-contained: every link in it points inside
the same folder.
