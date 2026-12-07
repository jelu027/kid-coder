<p align="center">
  <img src="docs/images/banner.svg" alt="kid-coder: Your kid's idea. Their code. The AI as the coach." width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-6366F1"></a>
  <a href="https://github.com/claudy027/kid-coder/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/claudy027/kid-coder/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Claude Code and Codex" src="https://img.shields.io/badge/works_with-Claude_Code_%C2%B7_Codex-8B5CF6">
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#two-modes">Modes</a> ·
  <a href="#how-a-session-works">How it works</a> ·
  <a href="#safety">Safety</a> ·
  <a href="#privacy">Privacy</a> ·
  <a href="#faq">FAQ</a>
</p>

**kid-coder** turns **Claude Code** or **OpenAI Codex** into a kid-friendly partner
for **kids and teens**, so they can **build their own games and apps** with AI, or
**learn to code** for real. Your child says what they want to make, and kid-coder
shrinks it into something that works today, then builds it one small, playable
step at a time, in any programming language.

<p align="center">
  <img src="docs/images/demo.gif" alt="Demo: a regular AI agent dumps a whole quiz app, while kid-coder in build mode asks the kid what the quiz should be about, builds a small first version and offers choices for what is next; in learn mode the kid types in the kid layout and an error becomes a hint; deleting or saving files outside the project is blocked and an unkind idea becomes a kind one; the session ends with a parent report." width="100%">
  <br>
  <sub>Build mode, learn mode, safe without supervision, and a report for you. (Sped up.)</sub>
</p>

> [!IMPORTANT]
> **For parents.** Set kid-coder up on **your own account**. You don't have to sit
> beside your kid: in kid mode the coach keeps them inside safe limits, and
> `PROGRESS.md` tells you what happened when you come back.

## Two modes

| 🛠️ **Build mode** | 🎓 **Learn mode** |
|---|---|
| Your kid is the **designer**: they decide what the game or app does, test every version and choose what's next. The AI writes the code and explains each change in one sentence, with optional "peek inside" moments where your kid changes a line themselves. | Your kid **types every line**. The AI coaches: 1–3 lines per step, errors become puzzles with two hints, and it never writes the code for them. No project in mind? A learning path goes from `print` to classes. |

Your kid picks the mode at the start and can switch any time, or you can lock one
for a project (see [Quick start](#quick-start)).

## Before and after

|  | Plain AI coding agent | With kid-coder |
|---|---|---|
| **Who's in charge** | Whoever types the prompt; the AI decides the details | Your kid decides: names, rules, colours, what comes next |
| **Step size** | 200 lines at once | One small, playable change at a time (learn mode: 1–3 lines they type) |
| **When it breaks** | The AI quietly fixes it | Build mode: fixed and explained in one sentence. Learn mode: a puzzle with two hints |
| **Big ideas** | "Build me an app" → an hour of code | "Build me an app" → a small version working in 10 minutes |
| **Want to learn?** | Not really its job | Learn mode, a learning path, and "peek inside" moments in build mode |
| **Words** | Jargon for grown-ups | Short sentences and everyday analogies, matched to the kid |
| **Safety** | Whatever it's asked | Stays in the project folder, kid-friendly content, no personal details |
| **At the end** | A chat log | `PROGRESS.md`: what they built, their decisions, what they learned |

## Quick start

kid-coder works **the same in Claude Code and OpenAI Codex**.

**1. Install** (once)

<table>
<tr><th>Claude Code</th><th>Codex</th></tr>
<tr><td>

```text
/plugin marketplace add claudy027/kid-coder
/plugin install kid-coder@kid-coder
```

</td><td>

```bash
npx skills add claudy027/kid-coder -a codex -g
git clone https://github.com/claudy027/kid-coder
python3 kid-coder/scripts/codex_hooks.py install
```

The next time Codex starts, trust the three kid-coder hooks when it asks.

</td></tr>
</table>

**2. Start a session** in your kid's project folder

| | Claude Code | Codex |
|---|---|---|
| Start | `/kid-coder:kid-start` | `$kid-start` |
| Start and lock a mode | `/kid-coder:kid-start build` (or `learn`) | `$kid-start build` (or `learn`) |
| Next hint | `/kid-coder:kid-hint` | `$kid-hint` |
| Finish and write the report | `/kid-coder:kid-done` | `$kid-done` |

Plain words work too: "Let's start a kid coding session."

**3. Answer two questions** (a nickname, and how much coding they've done), then
hand over the keyboard.

<details>
<summary><b>More install options</b></summary>

<br>

```bash
npx skills add claudy027/kid-coder -a codex           # Codex skills for this project only
npx skills add claudy027/kid-coder -a claude-code -g  # Claude Code skills without the plugin
python3 scripts/codex_hooks.py status                 # are the Codex hooks installed?
python3 scripts/codex_hooks.py uninstall              # remove them again
```

**Manual:** copy the five folders in `skills/` (kid-coder, kid-project-planner,
kid-start, kid-hint, kid-done) into `.claude/skills/` (Claude Code) or
`.agents/skills/` (Codex). On Windows, use `python` instead of `python3`.
`npx` needs [Node.js](https://nodejs.org) on your computer; your kid's projects
don't. Details: [docs/agents.md](docs/agents.md).

</details>

<details>
<summary><b>Optional: check your computer and make a project folder</b></summary>

<br>

```bash
python3 scripts/setup_check.py                          # which languages are ready?
python3 scripts/new_project.py quiz --lang java --open  # a project with the kid layout
```

`setup_check.py` lists which programming languages are installed, explains any
fix in plain words, and says whether the Codex hooks are set up. It never
installs anything. `new_project.py` creates `~/kid-projects/quiz/` with a
starter file and the kid layout, and `--open` opens it in VS Code.

</details>

## How a session works

1. **Any idea works:** a game, an app, a quiz, a calculator, a web page about
   their hobby, a homework timer, a story. The planner turns it into a first
   version that fits one session.
2. **Build or learn.** Your kid picks the mode, or you've locked one.
3. **Something works in about 10 minutes.** A question, a heading, a window.
4. **Small, playable steps.** Run it, see what changed, decide what's next.
   Specific praise for real wins and good ideas.
5. **Pacing.** A break is offered at 30–45 minutes.
6. **Memory.** `KID_SESSION.md` keeps the plan, the mode and the progress, so the
   next session picks up where you stopped.
7. **Parent report.** `PROGRESS.md`: what they built, their decisions (build
   mode) or what they did alone (learn mode), new ideas, ideas for next time.

kid-start turns **kid mode** on (a `.kid-mode` file in the project folder) and
kid-done turns it off. The safety hooks only act while kid mode is on.

### Any programming language

Your kid can build and learn in **whatever language they're curious about**. The
coaching is the same; only the syntax changes. kid-coder has ready-made guides,
starter files and a run key for:

| Python | JavaScript | Java | C# | C++ | Go | Rust | Ruby | Lua |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|

…and it coaches other languages too. With no preference, the coach suggests one
that fits the idea, often Python, or JavaScript for web pages (a browser needs
nothing installed). The language itself has to be on the computer:
`setup_check.py` shows what's there.

### The kid layout

In VS Code, each project opens as one screen: **the code on the left, the coach
on the right**, and the output underneath. Your kid presses **Ctrl+Shift+B** to
run, files save themselves, the text is big, and AI autocomplete is off, so in
learn mode they really type every line. No opening files, no typing commands.

<details>
<summary><b>How to set up the kid layout</b></summary>

<br>

1. Create the project with `python3 scripts/new_project.py my-project --lang python --open`
   (any supported language). It adds a `.vscode` folder with the layout.
2. When VS Code asks whether you trust the folder, choose **Yes** (the run key needs it).
3. Open the Claude Code or Codex panel on the right. Either one in a terminal
   works too; drag the terminal to the right.

Without VS Code, kid-coder works in a plain terminal: the coach runs the program
for your kid and creates any files they need.

</details>

<details>
<summary><b>See sample sessions and a parent report</b></summary>

<br>

**Build mode:**

> **Zara:** a game where you catch falling stars
>
> **Coach:** Love it. Let's start small: a basket at the bottom that you move with
> the arrow keys, and one star falling from the top. First decision: what colour
> should the stars be?
>
> **Zara:** pink!!
>
> **Coach:** Pink stars it is. Press Ctrl+Shift+B and try to catch one!

**Learn mode:**

> **Pip:** it says SyntaxError: unterminated string literal
>
> **Coach:** Ooh, a puzzle! Python is saying some words started with a quote mark
> but never finished. Look at line 6. What do words usually have on both sides?

Full examples: [build-mode session](examples/sample-build-session.md) ·
[learn-mode session](examples/sample-session.md) ·
[parent report](examples/sample-parent-report.md)

</details>

## What works where

| | Claude Code | Codex |
|---|:-:|:-:|
| Build mode and learn mode, planner, levels, language cards | ✅ | ✅ |
| Session memory and parent report | ✅ | ✅ |
| kid-start / kid-hint / kid-done | ✅ | ✅ |
| Hook that keeps the coach inside the project folder | ✅ | ✅ |
| Kid-mode reminder and resume after restart | ✅ | ✅ |
| Kid layout in VS Code | ✅ | ✅ |

Same skills, same hooks, one setup per tool. Details: [docs/agents.md](docs/agents.md).
Other Agent Skills tools may work too, but aren't tested yet.

## Safety

- 🧒 **The kid is in charge.** In build mode they decide everything; in learn mode they type every line.
- 📁 **Stays in the project folder.** No changes or deletes anywhere else, enforced by a hook in both tools.
- 🌈 **Kid-friendly.** Unsuitable ideas get a fun alternative ("zap asteroids, not people"), with no lecture.
- 🔒 **Private.** Only a nickname; no last names, ages, schools or other personal details.
- 💛 **Feelings first.** If your child seems upset, the coach pauses, suggests talking to you, and leaves you a gentle note.
- 🤖 **A helper, not a friend.** The coach never pretends to be a person.

<details>
<summary><b>What the hooks check, and their limits</b></summary>

<br>

| Hook | What it does |
|---|---|
| **folder-guard** | Blocks writes, moves and deletes outside the project folder: file edits (Claude Code's Write/Edit, Codex's patches), `rm`, `del`, `Remove-Item`, `>` redirects, `cd ..` tricks, nested `bash -c` |
| **kid-mode-reminder** | Adds a one-line reminder of kid mode and the current mode (build or learn) to every message |
| **session-resume** | Restores kid mode and the session notes after a restart or a long conversation |

The same hooks run in Claude Code (with the plugin) and Codex (after
`codex_hooks.py install`). They act only while kid mode is on, and each one has
tests. Full details and known limits: [docs/safety.md](docs/safety.md).

</details>

## Privacy

kid-coder has **no servers, accounts, analytics or tracking**. Session notes, the
report and your kid's code stay in the project folder. Delete the folder and it's
gone. Your conversation is still handled by your AI provider (Anthropic or OpenAI)
under *your* account, which is why the coach only ever uses a nickname.
More: [docs/privacy.md](docs/privacy.md).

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
Yes. Build mode needs almost no typing: your kid describes and decides. In learn
mode, steps are 1 to 3 lines and names stay short for beginners.
</details>

<details>
<summary><b>Who is it for?</b></summary>
<br>
Kids and teens, from first-timers to those who've coded before. The coach asks
how much coding they've done and picks a level: <b>Starter</b> (playful and
visual), <b>Explorer</b> (real terms, small challenges) or <b>Builder</b> (treated like a
junior developer: design choices, classes, files, clean-code habits). It moves up or
down as it watches them work.
</details>

<details>
<summary><b>Which programming languages does it teach?</b></summary>
<br>
Any. Python, JavaScript, Java, C#, C++, Go, Rust, Ruby and Lua have ready-made guides,
starter files and a run key; for other languages the coach follows the same pattern.
The language has to be installed beforehand (<code>scripts/setup_check.py</code> shows what's there).
</details>

<details>
<summary><b>Should I use Claude Code or Codex?</b></summary>
<br>
Whichever you already have. kid-coder works the same in both.
</details>

<details>
<summary><b>Do I need Python?</b></summary>
<br>
Only for the parent-side extras: the safety hooks and the helper scripts
(<code>setup_check.py</code>, <code>new_project.py</code>, <code>codex_hooks.py</code>) are written in
Python. Your kid can build and learn in any language without it.
</details>

<details>
<summary><b>Does my kid need their own account?</b></summary>
<br>
No, and they shouldn't have one for this. kid-coder is designed to run on your
account, and the coach stays within kid mode's safe limits even when you step away.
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
kid-coder is designed for families: one parent's account, one kid's project. It isn't
built or tested for classrooms.
</details>

<details>
<summary><b>How do I stop a session?</b></summary>
<br>
Say "we're done for today", or use kid-done (<code>/kid-coder:kid-done</code> in Claude Code,
<code>$kid-done</code> in Codex). The coach writes <code>PROGRESS.md</code>, saves where you
stopped, and turns kid mode off.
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
  kid-coder/                       the coach: build mode, learn mode, levels, language cards, safety
  kid-project-planner/             shrinks any idea into a one-session plan
  kid-start/ kid-hint/ kid-done/   start, hint and end a session
hooks/                             folder guard, kid-mode reminder, session resume (Claude Code and Codex)
templates/                         session templates, starter files, the VS Code kid layout
scripts/                           setup_check.py, new_project.py, codex_hooks.py (helpers for parents)
.claude-plugin/                    Claude Code plugin and marketplace manifests
docs/                              agents, safety, privacy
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
