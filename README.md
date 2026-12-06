# kid-coder

**Your kid's idea. Their code. The AI as the coach.**

kid-coder turns an AI coding agent (Claude Code, OpenAI Codex, Gemini CLI,
Cursor, GitHub Copilot, OpenCode and others) into a patient coding coach for
kids aged about **8 to 13**. Your child says what they want to make. The coach
shrinks it into something they can build today, then guides them one small
step at a time. **Your kid types every line.** The AI never writes the program
for them.

> **For parents only.** Run kid-coder on **your own account**, **sitting with
> your child**. It is not a babysitter, a chat buddy, or a classroom tool.

## What a session looks like

1. You open your AI coding tool in a new project folder and start a kid session.
2. The coach asks **you** for your child's first name or nickname and rough age.
   Nothing else: no last names, school, location or photos.
3. Your kid says what they want to make: "a Minecraft game", "a rainbow", "a
   story with a dragon". Any idea works; the coach finds a version that fits one session.
4. Step by step (1 to 3 lines at a time) your kid types, runs, and sees
   something new. Something works within about 10 minutes.
5. Errors become puzzles: two hints, then the fix is shown, and your kid still types it.
6. After 30 to 45 minutes the coach suggests a break.
7. At the end you get **PROGRESS.md**: what they built, new ideas learned, what
   they did alone vs with hints, and ideas for next time.

See [a sample session](examples/sample-session.md) and
[a sample parent report](examples/sample-parent-report.md).

Projects use only **Python 3** (turtle, tkinter, the standard library) or a
**plain web browser** (HTML and JavaScript). Nothing to install for your kid.

## Install

### Any agent (recommended)

With [Node.js](https://nodejs.org) installed on your computer, run this in the
folder where your kid will code, and pick your agent when asked:

```
npx skills add claudy027/kid-coder
```

Add `-g` to install for all your projects, or `-a <agent>` to pick the agent
(`claude-code`, `codex`, `gemini-cli`, `cursor`, `github-copilot`, `opencode`).

### Claude Code (adds commands and safety hooks)

Inside Claude Code:

```
/plugin marketplace add claudy027/kid-coder
/plugin install kid-coder@kid-coder
```

Then in your kid's project folder type `/kid-coder:kid-start`.

### Manual

Copy the two folders in [`skills/`](skills) into your agent's skills folder.
[docs/agents.md](docs/agents.md) lists the folder for each agent.

### What works where

| | Claude Code (plugin) | Codex | Gemini CLI | Cursor | Copilot | OpenCode |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Coaching skills (kid types, small steps, hints) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Project planner skill | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Session memory (KID_SESSION.md) and parent report | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Safety rules in the instructions | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `/kid-start`, `/kid-hint`, `/kid-done` commands | ✅ | ➖ | ➖ | ➖ | ➖ | ➖ |
| Safety hooks that **enforce** folder, install and network rules | ✅ | ➖ | ➖ | ➖ | ➖ | ➖ |
| Kid-mode reminder on every message and resume after restart | ✅ | ➖ | ➖ | ➖ | ➖ | ➖ |

➖ means the agent follows the rule from the skill's instructions, but nothing
extra enforces it. In those agents, say "Let's start a kid coding session" to begin
and "We're done for today" to end. Details: [docs/agents.md](docs/agents.md).

## Before the first session

```
python3 scripts/setup_check.py              (Windows: python scripts\setup_check.py)
python3 scripts/new_project.py my-game --world games
```

`setup_check.py` checks that Python and the turtle drawing window work, and
explains any fix in plain words. It never installs anything.
`new_project.py` makes a project folder (in `~/kid-projects/`) with a starter file
for one of the three worlds: `games`, `art`, `stories`.

## Safety

- **The kid types; the coach coaches.** The agent writes only the session notes
  and the parent report.
- **Stays in the project folder.** No changes or deletes anywhere else.
- **No installs** without you. In Claude Code, the hook asks you to approve.
- **No network.** No downloads, websites or web searches in kid mode.
- **Age-appropriate.** Unsuitable ideas get a fun alternative ("zap asteroids,
  not people"), with no lecture.
- **Feelings first.** If your child seems upset, the coach stops and suggests
  talking to you.
- **A helper, not a friend.** The coach doesn't pretend to be a person.

No software is perfect. Stay with your child, keep the project in its own
folder, and read [docs/safety.md](docs/safety.md) for what each protection does and
doesn't cover.

## Privacy

kid-coder adds no servers, accounts, analytics or tracking. The files it creates
(`KID_SESSION.md`, `PROGRESS.md`, `.kid-mode` and your kid's code) stay in the
project folder on your computer. Delete the folder to delete everything.
Your conversation is still handled by your AI provider under **your** account
and its privacy terms. That's one reason the coach only ever uses a nickname.
See [docs/privacy.md](docs/privacy.md).

## FAQ

**My kid can't type fast. Will this work?**
Yes. Steps are 1 to 3 lines, and the coach keeps names short for younger kids.
For an 8-year-old, you can read the steps aloud.

**Why won't it just write the game? It would be faster.**
Because then your kid learns to watch, not to code. If they get stuck, the
coach shrinks the step or shows the fix, and your kid still types it.

**Which AI tool should I use?**
Any you already have. Claude Code gets the extra safety hooks and commands; the
coaching is the same everywhere.

**Does my kid need their own account?**
No, and they shouldn't have one for this. kid-coder is designed to run on your
account, with you present.

**Can teachers use it in a classroom?**
kid-coder v1 is designed for one parent with one child. It isn't built or
tested for classrooms.

**What ages?**
About 8 to 13. The coach adjusts words, step size and tools for 8-10 and 11-13.

**Can it make Minecraft mods or Roblox games?**
Not in v1: those need extra software. The planner offers a no-install version
of the idea (like a turtle "builder") that captures the fun part.

**How do I stop a session?**
Say "we're done" (or `/kid-coder:kid-done` in Claude Code). The coach writes the
report and, in Claude Code, turns kid mode off.

**How do I report a safety problem?**
See [SECURITY.md](SECURITY.md), or open a "Safety issue" on GitHub.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Licensed under [MIT](LICENSE).
