# Privacy

## Short version

kid-coder itself collects nothing. It has no servers, accounts, analytics,
telemetry or tracking. Everything it creates stays in your kid's project
folder on your computer.

## What kid-coder stores, and where

| File | Where | What's in it |
|---|---|---|
| `KID_SESSION.md` | project folder | Nickname, coding level, today's goal, milestones, concepts covered |
| `PROGRESS.md` | project folder | The parent report: what was built and learned |
| `.kid-mode` | project folder | One line saying kid mode is on (Claude Code plugin) |
| Your kid's code | project folder | Whatever they typed |

The skills and plugin files live wherever your agent installs them (for example
`~/.claude/plugins/` or `.agents/skills/`). They contain no personal data.

## What the coach asks for

Only the child's **first name or nickname** and **how much coding they've done**, from **you**.
It never asks for last names, school, town, address, birthday, photos, emails,
or account details. If your child mentions them, the coach doesn't repeat or
save them. Kid programs shouldn't collect personal details either.

## Your AI provider

kid-coder runs inside an AI coding tool, and that tool sends your conversation
to its AI provider (for example Anthropic, OpenAI, Google, GitHub or Cursor)
under **your** account and **their** privacy terms. kid-coder can't change that.
It can keep what's shared small, which is why only a nickname is used.

Things you can do:
- Check your provider's data and training settings for your account.
- Use a nickname rather than your child's real name.
- Run kid-coder on your own account, as intended, and read PROGRESS.md afterwards.

## Deleting everything

- **One project:** delete the project folder. That removes the code,
  `KID_SESSION.md`, `PROGRESS.md` and `.kid-mode`.
- **Just the notes:** delete `KID_SESSION.md` and `PROGRESS.md`.
- **The skills:** `npx skills remove kid-coder kid-project-planner`, or delete the
  skill folders from your agent's skills folder.
- **The Claude Code plugin:** in a terminal, `claude plugin uninstall kid-coder@kid-coder`,
  then `claude plugin marketplace remove kid-coder` (or use the `/plugin` menu).
- **Conversation history:** kept by your AI tool and provider. See their
  documentation to delete it.
