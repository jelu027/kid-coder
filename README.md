<p align="center">
  <img src="docs/images/banner.svg" alt="kid-coder: Your kid's idea. Their code. The AI as the coach." width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-6366F1"></a>
  <a href="https://github.com/claudy027/kid-coder/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/claudy027/kid-coder/actions/workflows/ci.yml/badge.svg"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-8B5CF6"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#how-a-session-works">How it works</a> ·
  <a href="#safety">Safety</a> ·
  <a href="#privacy">Privacy</a> ·
  <a href="#faq">FAQ</a>
</p>

**kid-coder** turns your AI coding agent into a kid-friendly partner for
**kids and teens**, so they can **build their own games and apps** with AI, or
**learn to code** for real. Your child says what they want to make, and kid-coder
shrinks it into something that works today, then builds it one small, playable
step at a time, in any programming language.

| 🛠️ **Build mode** | 🎓 **Learn mode** |
|---|---|
| Your kid is the designer: they decide what the game or app does, test every version and choose what's next. The AI writes the code and explains each change in one sentence. | Your kid types every line. The AI coaches: 1–3 lines per step, errors become puzzles with hints, and the AI never writes the code for them. |

<p align="center">
  <img src="docs/images/demo.gif" alt="Demo: a regular AI agent writes a whole quiz app, while kid-coder plans small steps and gives the kid one line to type; in the kid layout (code left, coach right) an error becomes a hint instead of a fix; deleting or saving files outside the project is blocked and an unkind idea becomes a kind one; the session ends with a parent report." width="100%">
  <br>
  <sub>What only kid-coder does: coaching instead of writing, the kid layout, hints instead of fixes, safe without supervision, and a report for you. (Sped up.)</sub>
</p>

> [!IMPORTANT]
> **For parents.** Set kid-coder up on **your own account**. You don't have to sit
> beside your kid: in kid mode the coach keeps them inside safe limits, and
> `PROGRESS.md` tells you what happened when you come back.

## Before and after

|  | Plain AI coding agent | With kid-coder |
|---|---|---|
| **Who's in charge** | Whoever types the prompt; the AI decides the details | Your kid decides: names, rules, colours, what comes next |
| **Step size** | 200 lines at once | One small, playable change at a time (learn mode: 1–3 lines they type) |
| **When it breaks** | The AI quietly fixes it | Build mode: fixed and explained in one sentence. Learn mode: a puzzle with two hints |
| **Big ideas** | "Build me an app" → an hour of code | "Build me an app" → a small version working in 10 minutes |
| **Want to learn?** | Not really its job | Learn mode, a learning path from print to classes, and "peek inside" moments in build mode |
| **Words** | Jargon for grown-ups | Short sentences and everyday analogies, matched to the kid |
| **Safety** | Whatever it's asked | Stays in the project folder, kid-friendly content, no personal details |
| **At the end** | A chat log | `PROGRESS.md`: what they built, their decisions, what they learned |

## Quick start

**1. Install** the skills for your agent. Run this in the folder where your kid will code:

```bash
npx skills add claudy027/kid-coder
```

**2. Start a session.** Open your agent in that folder and say:

```text
Let's start a kid coding session.
```

**3. Answer two questions.** The coach asks *you* only for your child's nickname
and how much coding they've done. Then hand over the keyboard.

<details>
<summary><b>Claude Code: install as a plugin</b> (adds commands and safety hooks)</summary>

<br>

```text
/plugin marketplace add claudy027/kid-coder
/plugin install kid-coder@kid-coder
```

In your kid's project folder, type `/kid-coder:kid-start` to begin.
`/kid-coder:kid-hint` gives the next hint, and `/kid-coder:kid-done` writes the parent report and
turns kid mode off.

</details>

<details>
<summary><b>Other ways to install</b> (one agent, all projects, manual copy)</summary>

<br>

```bash
npx skills add claudy027/kid-coder -a codex        # one agent
npx skills add claudy027/kid-coder -g -a cursor    # all your projects
```

Agents: `claude-code`, `codex`, `gemini-cli`, `cursor`, `github-copilot`, `opencode` and
[many more](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).
`npx` needs [Node.js](https://nodejs.org) on your computer. Your kid's projects don't.

**Manual:** copy `skills/kid-coder` and `skills/kid-project-planner` into your agent's
skills folder. [docs/agents.md](docs/agents.md) lists the folder for each agent.

</details>

<details>
<summary><b>Optional: check your computer and make a project folder</b></summary>

<br>

```bash
python3 scripts/setup_check.py                    # Windows: python scripts\setup_check.py
python3 scripts/new_project.py quiz --lang java --open   # any of the languages below
```

`setup_check.py` lists which programming languages are ready on your computer,
and explains any fix in plain words. It never installs anything. `new_project.py` creates
`~/kid-projects/quiz/` with a starter file and the kid layout, and `--open`
opens it in VS Code or Cursor.

</details>

## How a session works

1. **Any idea works:** a game, an app, a quiz, a calculator, a web page about
   their hobby, a homework timer, a story. The planner finds a first version that
   fits one session. No idea yet? There's a learning path, from `print` to classes.
2. **Build or learn.** Your kid picks the mode and can switch any time. You can
   lock one: `/kid-coder:kid-start learn` (or `build`), or a `mode: learn` line
   in `.kid-mode`.
3. **Something works in about 10 minutes.** A question, a heading, a window.
4. **Small, playable steps.** Run it, see what changed, decide what's next.
   Specific praise for real wins and good ideas.
5. **Pacing.** A break is offered at 30–45 minutes.
6. **Memory.** `KID_SESSION.md` keeps the plan and progress, so the next session picks up where you stopped.
7. **Parent report.** `PROGRESS.md`: what they built, their decisions or what they did alone, new ideas, ideas for next time.

### Any programming language

Your kid can learn in **whatever language they're curious about**. The coaching
is the same; only the syntax changes. kid-coder has ready-made guides, starter
files and a run key for:

| Python | JavaScript | Java | C# | C++ | Go | Rust | Ruby | Lua |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|

…and it coaches other languages too. With no preference, the coach suggests
Python, or JavaScript for kids who want web pages (a browser needs nothing
installed). `setup_check.py` shows which languages are already on your computer.

### The kid layout

In VS Code or Cursor, each project opens as one screen: **the code on the left,
the coach on the right**, and the output underneath. Your kid presses
**Ctrl+Shift+B** to run, files save themselves, the text is big, and AI
autocomplete is switched off so they really type every line. No opening files,
no typing commands: just code.

<details>
<summary><b>How to set up the kid layout</b></summary>

<br>

1. Create the project with `python3 scripts/new_project.py my-project --open`
   (or open any project made by it). It adds a `.vscode` folder with the layout.
2. When VS Code or Cursor asks whether you trust the folder, choose **Yes**
   (the run key needs it).
3. Open your AI agent's chat panel on the right: Claude Code, Copilot Chat or
   Cursor's agent. Claude Code in a terminal works too; drag the terminal to the right.
4. In Cursor, also switch off **Cursor Tab** (bottom-right) for kid sessions.

Without VS Code or Cursor, kid-coder works in a plain terminal: the coach runs
the program for your kid and creates any files they need.

</details>

<details>
<summary><b>See a sample session and parent report</b></summary>

<br>

> **Coach:** Your file `main.py` is open on the left. Type:
> ```python
> answer = input("What is 7 x 8? ")
> ```
> `input` asks a question and waits for you to type. Press Ctrl+Shift+B to run it. What happens?
>
> *…ten minutes later…*
>
> **Pip:** it says SyntaxError: unterminated string literal
>
> **Coach:** Ooh, a puzzle! Python is saying some words started with a quote mark
> but never finished. Look at line 6. What do words usually have on both sides?

Full examples: [learn-mode session](examples/sample-session.md) ·
[build-mode session](examples/sample-build-session.md) ·
[sample parent report](examples/sample-parent-report.md)

</details>

## What works where

The coaching works in every agent that supports [Agent Skills](https://agentskills.io).
Claude Code also adds commands and hooks that **enforce** the safety rules.

| | Claude Code + plugin | Codex · Gemini CLI · Cursor · Copilot · OpenCode |
|---|:-:|:-:|
| Coaching, planner, levels guide, error puzzles | ✅ | ✅ |
| Session memory and parent report | ✅ | ✅ |
| Safety rules in the instructions | ✅ | ✅ |
| Start / hint / done commands | ✅ | say it in words |
| Hook that keeps the coach inside the project folder | ✅ | ➖ |
| Kid-mode reminder and resume after restart | ✅ | re-reads `KID_SESSION.md` |

Install paths and details for each agent: [docs/agents.md](docs/agents.md).

## Safety

- 🧒 **The kid is in charge.** In build mode they decide everything; in learn mode they type every line.
- 📁 **Stays in the project folder.** No changes or deletes anywhere else.
- 🌈 **Kid-friendly.** Unsuitable ideas get a fun alternative ("zap asteroids, not people"), with no lecture.
- 💛 **Feelings first.** If your child seems upset, the coach pauses, suggests talking to you, and leaves you a gentle note.
- 🤖 **A helper, not a friend.** The coach never pretends to be a person.

<details>
<summary><b>What the Claude Code hooks check, and their limits</b></summary>

<br>

| Hook | What it does |
|---|---|
| **folder-guard** | Blocks writes, moves and deletes outside the project folder (file tools, `rm`, `del`, `Remove-Item`, `>` redirects, `cd ..` tricks, nested `bash -c`) |
| **kid-mode-reminder** | Adds a one-line reminder of kid mode and the current mode (build or learn) to every message |
| **session-resume** | Restores kid mode and the session notes after a restart or a long conversation |

Hooks act only while kid mode is on, and each one has tests. Outside Claude Code,
safety comes from the skill's instructions alone, so keep your agent's "ask before
running commands" setting on. Full details and known limits: [docs/safety.md](docs/safety.md).

</details>

## Privacy

kid-coder has **no servers, accounts, analytics or tracking**. Session notes, the
report and your kid's code stay in the project folder. Delete the folder and it's
gone. Your conversation is still handled by your AI provider under *your* account,
which is why the coach only ever uses a nickname. More: [docs/privacy.md](docs/privacy.md).

## FAQ

<details>
<summary><b>Will it write the game for my kid?</b></summary>
<br>
In build mode, yes: your kid designs it and the AI codes it, one small step at a
time, explaining as it goes. In learn mode, no: your kid types every line, because
that's how they learn to code. You can lock either mode for a project.
</details>

<details>
<summary><b>My kid can't type fast. Will this work?</b></summary>
<br>
Yes. Steps are 1 to 3 lines and names stay short for beginners. If reading
is still hard, you can read the steps aloud.
</details>

<details>
<summary><b>Which programming languages does it teach?</b></summary>
<br>
Any. Python, JavaScript, Java, C#, C++, Go, Rust, Ruby and Lua have ready-made guides,
starter files and a run key; for other languages the coach follows the same pattern.
The language has to be installed beforehand (<code>scripts/setup_check.py</code> shows what's there).
</details>

<details>
<summary><b>Do I need Python?</b></summary>
<br>
Only for the optional extras: the Claude Code safety hooks and the two helper scripts
are written in Python. Your kid can learn any language without it.
</details>

<details>
<summary><b>Which AI tool should I use?</b></summary>
<br>
Any one you already have. The coaching is the same everywhere. Claude Code
adds the safety hooks and commands.
</details>

<details>
<summary><b>Does my kid need their own account?</b></summary>
<br>
No, and they shouldn't have one for this. kid-coder is designed to run on your
account, and the coach stays within kid mode's safe limits even when you step away.
</details>

<details>
<summary><b>Who is it for?</b></summary>
<br>
Kids and teens, from first-timers to those who've coded before. The coach asks
you how much coding they've done and picks a level: <b>Starter</b> (playful and
visual), <b>Explorer</b> (real terms, small challenges) or <b>Builder</b> (treated like a
junior developer: design choices, classes, files, clean-code habits). It moves up or
down as it watches them work.
</details>

<details>
<summary><b>Can it make Minecraft mods or Roblox games?</b></summary>
<br>
Not directly: Roblox Studio, Unity and Minecraft are big apps of their own that kid-coder
doesn't drive. But your kid can learn the same language here (Lua for Roblox, C# for
Unity, Java for Minecraft), and those skills carry straight over.
</details>

<details>
<summary><b>Can teachers use it in a classroom?</b></summary>
<br>
v1 is designed for one parent with one child. It isn't built or tested for classrooms.
</details>

<details>
<summary><b>How do I stop a session?</b></summary>
<br>
Say "we're done for today", or type <code>/kid-coder:kid-done</code> in Claude Code. The
coach writes <code>PROGRESS.md</code> and saves where you stopped.
</details>

<details>
<summary><b>How do I report a safety problem?</b></summary>
<br>
See <a href="SECURITY.md">SECURITY.md</a>, or open a "Safety issue". Please don't
include your child's personal details.
</details>

<details>
<summary><b>What's in this repository?</b></summary>
<br>

```text
skills/
  kid-coder/              the coach: SKILL.md + references (concepts, learning path, tools, levels, safety)
  kid-project-planner/    shrinks any idea into a one-session plan
templates/                session templates, starter files and the VS Code kid layout
scripts/                  setup_check.py, new_project.py (helpers for parents)
claude-code/              optional Claude Code commands and hooks
.claude-plugin/           Claude Code plugin and marketplace manifests
docs/                     agents, safety, privacy
examples/  evals/  tests/
```

</details>

## Contributing

Ideas, better explanations and reports from real sessions are very welcome.
If kid-coder helped your family, a ⭐ on the repo helps other parents find it.
See [CONTRIBUTING.md](CONTRIBUTING.md).

<p align="center">
  <img src="docs/images/logo.svg" alt="" width="48"><br>
  <sub>MIT licensed · Made for parents and their young coders</sub>
</p>
