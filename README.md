<p align="center">
  <img src="docs/images/banner.svg" alt="kid-coder: Your kid's idea. Their code. The AI as the coach." width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-6366F1"></a>
  <a href="https://github.com/jelu027/kid-coder/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/jelu027/kid-coder/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Claude Code and Codex" src="https://img.shields.io/badge/works_with-Claude_Code_%C2%B7_Codex-8B5CF6">
</p>

**kid-coder** turns **Claude Code** or **OpenAI Codex** into a kid-friendly partner,
so kids and teens can **build their own games and apps** with AI, or **learn to
code** for real, in any programming language.

<p align="center">
  <img src="docs/images/demo.gif" alt="Demo: in learn mode the kid types each line the coach gives; when the program crashes, the coach gives a hint instead of a fix; in build mode the coach asks one design question and builds the rest; a request to delete the Downloads folder is blocked by the folder guard." width="100%">
</p>

> [!IMPORTANT]
> **For parents.** Set it up on **your own account**. You don't have to sit beside
> your kid: the coach keeps them inside safe limits, and `PROGRESS.md` tells you
> what happened when you come back.

## Two modes

| 🛠️ **Build mode** | 🎓 **Learn mode** |
|---|---|
| Your kid is the **designer**: they decide what it does, test every version and choose what's next. The AI writes the code in small, playable steps and explains each change in one sentence. | Your kid **types every line**. The AI coaches: 1–3 lines per step, errors become puzzles with hints. No idea yet? A learning path goes from `print` to classes. |

Your kid picks the mode and can switch any time, or you can lock one.

## Quick start

**1. Install** (once)

<table>
<tr><th>Claude Code</th><th>Codex</th></tr>
<tr><td>

```text
/plugin marketplace add jelu027/kid-coder
/plugin install kid-coder@kid-coder
/kid-coder:kid-setup
```

</td><td>

```text
npx skills add jelu027/kid-coder -a codex -g
$kid-setup
```

</td></tr>
</table>

**kid-setup** gets the computer ready: it checks for Python 3 (the safety hooks
need it) and offers to install it, sets up the hooks, and tells you which
programming languages are installed. In Codex, trust the three kid-coder hooks
the next time it asks.

**2. Use it** in your kid's project folder

| | Claude Code | Codex |
|---|---|---|
| Start | `/kid-coder:kid-start` | `$kid-start` |
| Start and lock a mode | `/kid-coder:kid-start build` (or `learn`) | `$kid-start build` (or `learn`) |
| Next hint | `/kid-coder:kid-hint` | `$kid-hint` |
| Finish and write the report | `/kid-coder:kid-done` | `$kid-done` |

The coach asks for a nickname and how much coding they've done, then your kid
takes over.

### In Claude or ChatGPT chat

No install and no terminal: download **`kid-coder.zip`** (and
**`kid-project-planner.zip`**) from the
[latest release](https://github.com/jelu027/kid-coder/releases/latest) and
upload them without unzipping.

- **Claude:** turn on code execution in *Settings → Capabilities*, then
  *Customize → Skills → + → Upload a skill*.
- **ChatGPT:** *Skills → New skill → Upload*, on plans that have skills.

Then your kid says what they want to make. In build mode, games and web pages
appear right in the chat to play. In learn mode, your kid types each line in the
chat box and the coach runs it. At the end the coach gives the finished code to
save and a short report for you. Chat works best for web games and Python, and
it can't touch files on the computer, so there are no hooks to set up.

## How it works

- **Any idea, shrunk to fit today:** a quiz, a timer, a web page, a story, a game.
  Something works in about 10 minutes.
- **Any language:** Python, JavaScript, Java, C#, C++, Go, Rust, Ruby, Lua and
  more. It just needs to be installed.
- **Pitched at their level:** Starter, Explorer or Builder, adjusted as it goes.
- **Remembers:** `KID_SESSION.md` keeps the plan, so the next session picks up
  where they stopped.
- **Reports to you:** `PROGRESS.md` says what they built, what they decided or
  did alone, and ideas for next time. See [an example](examples/sample-parent-report.md)
  and [a build-mode session](examples/sample-build-session.md).

## Safety

- 📁 **Stays in the project folder.** A hook blocks any write, move or delete
  outside it, in Claude Code and Codex.
- 🌈 **Kid-friendly.** Unsuitable ideas get a fun alternative, with no lecture.
- 🔒 **Private.** Only a nickname: no ages, schools or other personal details.
- 💛 **Feelings first.** If your kid seems upset, the coach pauses, suggests
  talking to you, and leaves you a note.
- 🤖 **A helper, not a friend.** It never pretends to be a person.

The hooks act only while kid mode is on (kid-start turns it on, kid-done turns it
off). Limits: they check commands, not the programs your kid writes; and without
the hooks, safety relies on the skill's instructions alone.

## Privacy

No servers, accounts or tracking. Everything stays in the project folder;
delete the folder to delete it all. Your chats are handled by Anthropic or
OpenAI under your account, which is why the coach only uses a nickname.

## FAQ

<details>
<summary><b>Will it write the code for my kid?</b></summary>
<br>
In build mode, yes, one small step at a time while your kid designs it. In learn
mode, no: your kid types every line. You can lock either mode.
</details>

<details>
<summary><b>Does my kid need their own account?</b></summary>
<br>
No. kid-coder is designed to run on your account.
</details>

<details>
<summary><b>Can it make Roblox, Unity or Minecraft projects?</b></summary>
<br>
Not inside those apps, but your kid can learn their languages here (Lua, C#,
Java), and the skills carry over.
</details>

<details>
<summary><b>Do I need Python?</b></summary>
<br>
Only for the safety hooks, and kid-setup installs it for you if it's missing
(after asking). Your kid can use any language.
</details>

## Contributing

Ideas and reports from real sessions are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md).
Found a safety problem? See [SECURITY.md](SECURITY.md). If kid-coder helped your
family, a ⭐ helps other parents find it.

<p align="center"><sub>MIT licensed</sub></p>
