# Installing kid-coder in each agent

kid-coder's core is two plain [Agent Skills](https://agentskills.io/specification):
`skills/kid-coder` and `skills/kid-project-planner`. Any agent that supports
the `SKILL.md` standard can use them. Claude Code also gets an optional plugin
layer with commands and safety hooks.

The paths below come from each agent's own documentation (checked December 2026).
Agents change quickly, so if a path doesn't work, check the agent's docs.

## The easy way: `npx skills`

The [`skills` CLI](https://github.com/vercel-labs/skills) installs skills into the
right folder for each agent. You need Node.js on **your** computer. Your kid's
projects never need it.

```
npx skills add claudy027/kid-coder                 # asks which agents
npx skills add claudy027/kid-coder -a codex        # one agent
npx skills add claudy027/kid-coder -g -a cursor    # for all your projects
npx skills add claudy027/kid-coder --list          # see what's inside first
```

Run it in the folder where your kid will code (for example `~/kid-projects`),
or add `-g` to install for your user account.

## Per agent

### Claude Code

**Plugin (recommended: adds commands and hooks):**

```
/plugin marketplace add claudy027/kid-coder
/plugin install kid-coder@kid-coder
```

From a terminal: `claude plugin marketplace add claudy027/kid-coder` then
`claude plugin install kid-coder@kid-coder`.

- Commands are namespaced by the plugin: `/kid-coder:kid-start`,
  `/kid-coder:kid-hint`, `/kid-coder:kid-done`.
- The hooks need Python 3 (`python3`, `python` or `py`) and run through Git Bash
  on Windows. Run `scripts/setup_check.py` to check.

**Skills only:** `npx skills add claudy027/kid-coder -a claude-code`, or copy
the skill folders to `.claude/skills/` (project) or `~/.claude/skills/` (user).

### OpenAI Codex CLI

- Skills: `.agents/skills/` in the project, or `~/.agents/skills/` for your user.
- Instruction file: Codex reads `AGENTS.md`. You don't need it for kid-coder;
  the skills are enough.
- Start with: "Let's start a kid coding session."

### Gemini CLI

- Skills: `.gemini/skills/` or `.agents/skills/` in the project; `~/.gemini/skills/`
  or `~/.agents/skills/` for your user.
- Instruction file: `GEMINI.md` (this repo's version imports `AGENTS.md`).
- Gemini CLI's docs note it is being succeeded by **Antigravity CLI**; the
  `skills` CLI supports it as `-a antigravity-cli`.

### Cursor

- Skills: `.cursor/skills/` or `.agents/skills/` in the project; `~/.cursor/skills/`
  for your user. Cursor also reads `.claude/skills/`.
- Use Agent mode and say "Let's start a kid coding session."

### GitHub Copilot

- Skills: `.github/skills/`, `.agents/skills/` or `.claude/skills/` in the
  project; `~/.copilot/skills/` or `~/.agents/skills/` for your user.
- Works in Copilot agent mode (VS Code and other editors) and Copilot CLI.

### OpenCode

- Skills: `.opencode/skills/` or `.agents/skills/` in the project;
  `~/.config/opencode/skills/` for your user. OpenCode also reads `.claude/skills/`.

### Other agents

Any agent in the [`skills` CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)
works the same way. If your agent doesn't support skills, point it at
`skills/kid-coder/SKILL.md` and ask it to follow that file.

## The kid layout (VS Code and Cursor)

Projects made with `scripts/new_project.py` include a `.vscode` folder so your
kid sees one screen: the code on the left, the coach on the right, output
underneath.

- **Run:** Ctrl+Shift+B (Cmd+Shift+B on a Mac) runs `main.py` or opens
  `index.html`. It's a plain VS Code task, so it needs no extensions.
- **Calm editor:** big text, autosave, no minimap or breadcrumbs, no AI
  autocomplete (`editor.inlineSuggest.enabled: false`, Copilot off), so the kid
  really types every line.
- **Coach on the right:** open your agent's panel there. That's the Claude Code
  extension, Copilot Chat, or Cursor's agent. Claude Code in a terminal works too:
  drag the terminal panel to the right side.
- **Trust the folder** when asked, or the run key won't work.
- **Cursor:** also switch off Cursor Tab (bottom-right) for kid sessions; its
  suggestions aren't controlled by the settings file.

`python3 scripts/new_project.py my-project --lang <language> --open` creates the
project and opens it in VS Code or Cursor in one go. Languages: `python`,
`python-window`, `python-turtle`, `web`, `javascript`, `java`, `csharp`, `cpp`,
`go`, `rust`, `ruby`, `lua`. Compiled languages (C++, Rust) build and run in one
key press; the language must already be installed.

## Feature matrix

| Feature | Where it lives | Claude Code + plugin | Other agents |
|---|---|:-:|:-:|
| Coaching (kid types, 1-3 line steps, specific praise) | `skills/kid-coder` | ✅ | ✅ |
| Planner (shrink any idea, runnable milestones) | `skills/kid-project-planner` | ✅ | ✅ |
| Levels guide, concepts, learning path, tools, error puzzles | skill `references/` | ✅ | ✅ |
| Session memory `KID_SESSION.md`, parent report `PROGRESS.md` | written by the agent | ✅ | ✅ |
| Safety rules (folder, installs, network, content, privacy, feelings) | skill instructions | ✅ | ✅ |
| Start/hint/end commands | `claude-code/commands` | ✅ | say it in words |
| folder-guard (blocks writes/deletes outside the project) | `claude-code/hooks` | ✅ enforced | instructions only |
| install-guard (safe-list installs only) | `claude-code/hooks` | ✅ enforced | instructions only |
| network-guard (no downloads, web tools or sites) | `claude-code/hooks` | ✅ enforced | instructions only |
| kid-mode reminder on every message | `claude-code/hooks` | ✅ | re-reads KID_SESSION.md |
| Resume kid mode after restart or compaction | `claude-code/hooks` | ✅ | re-reads KID_SESSION.md |

Outside Claude Code, many agents have their own permission settings. Keeping
"ask before running commands" switched on is a good extra safeguard for kid sessions.

## Dry-run checked layouts

The CI and the maintainers check these layouts:

- Claude Code: `.claude/skills/kid-coder/SKILL.md`, `.claude/skills/kid-project-planner/SKILL.md`
- Universal (Codex, Gemini CLI, Cursor, Copilot, OpenCode, Amp...): `.agents/skills/kid-coder/SKILL.md`, ...

Each installed skill folder is self-contained: every link in it points inside
the same folder.
