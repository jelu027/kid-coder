# Safety

kid-coder is designed for real family life: **a parent sets it up on their own
account, and the kid often codes while the parent is busy elsewhere.** So the
rules assume nobody is watching: the coach stays in the project folder, keeps
the kid off the web, keeps content kid-friendly, and writes anything it declined
into `PROGRESS.md` for you.

## Two layers

1. **Instructions (every agent).** The safety rules are written into the
   kid-coder skill itself ([safety-rules.md](../skills/kid-coder/references/safety-rules.md)),
   so every agent that loads the skill follows them.
2. **Hooks (Claude Code plugin only).** Small Python scripts that check each
   action *before* it happens and allow or block it. They act only while kid
   mode is on (a `.kid-mode` file exists in the project folder).

Instructions guide the AI; hooks enforce. An AI can misunderstand
instructions, so where hooks exist they are a second line of defence.

## The rules

| Rule | What the coach does | Claude Code hook |
|---|---|---|
| Kid types the code | Shows 1-3 lines at a time; only writes `KID_SESSION.md`, `PROGRESS.md`, and a starter file when asked | (none: this is coaching, not a hazard) |
| Stay in the project folder | Never creates, changes or deletes files elsewhere (`C:\`, home, Desktop, Downloads...); won't delete files the kid didn't make | **folder-guard** blocks it |
| No web for the kid | No browsing, downloads or APIs; kid programs work offline | **network-guard** blocks it |
| Kid-friendly content | Offers a fun alternative in one sentence, no lecture | (instructions) |
| Privacy | Asks only for a nickname and coding experience; never stores personal details | (instructions) |
| Feelings first | If your kid seems upset, stops, suggests talking to you or another trusted grown-up, and leaves a gentle "Worth a chat" note in `PROGRESS.md` | (instructions) |
| Helper, not a friend | Never claims feelings, never asks for secrets | (instructions) |

## What the hooks check

**folder-guard** (file tools and shell commands)
- Write/Edit/NotebookEdit outside the project folder → blocked.
- Shell deletes, moves, copies and writes (`rm`, `del`, `Remove-Item`, `mv`,
  `cp`, `mkdir`, `touch`, `Set-Content`, `Out-File`, `sed -i`, `find -delete`,
  `>` redirects...) that touch a path outside the folder → blocked.
- Follows `cd` inside a command (`cd .. && rm -rf x` is caught).
- Looks inside `bash -c`, `powershell -Command`, `cmd /c`, `eval`.
- Blocks changes to the project's `.claude/` folder, so settings and hooks
  can't be switched off from inside a session.
- Blocks what it can't read: unknown `$VARIABLES` in paths, encoded PowerShell,
  `xargs rm`.

**network-guard**: `curl`, `wget`, `Invoke-WebRequest`, `ssh`, `scp`,
`git clone/pull/push/fetch`, `gh`, opening websites, any command with a web
address, Python/Node code using web libraries, `python -m http.server`, and the
WebFetch/WebSearch tools → blocked.

Every hook has tests ([tests/](../tests)) that check the bad cases are really
blocked and normal commands really go through, on Windows, macOS and Linux.

## Known limits (please read)

- **Hooks only exist in Claude Code.** Elsewhere, safety depends on the AI
  following its instructions. Many agents also ask "allow this command?"; when
  you're away, your kid will see those prompts, so keep kid sessions in Claude
  Code with the plugin if you can, or set your agent to ask before commands.
- **Hooks read commands, not minds.** A program the kid writes and runs (for
  example a Python script that deletes files) is not inspected line by line.
  The coach shows every line before the kid types it.
- **Shell parsing is best-effort.** The guards are conservative (unclear
  commands get blocked), but unusual tricks may slip through.
- **Hooks need Python 3** (`python3`, `python` or `py`). On Windows they run in
  Git Bash, which Claude Code normally uses. If Python or Git Bash is missing,
  the hooks can't run and the instructions are the only layer. Run
  `scripts/setup_check.py`.
- **Kid mode can be turned off** by deleting `.kid-mode` (that's what
  `/kid-coder:kid-done` does). A curious kid could do this too, so glance at
  `PROGRESS.md` and the project folder afterwards.
- **Content filtering** relies on the AI model and the skill's instructions.

## Good habits

- Use a dedicated folder like `~/kid-projects/` with nothing else in it.
- Start the session with `/kid-coder:kid-start` (or "Let's start a kid coding
  session") before you step away, so kid mode is on.
- Read `PROGRESS.md` together afterwards: what they built, what was blocked,
  and anything worth a chat.

## Reporting a problem

If kid-coder did something unsafe or unsuitable, please report it. See
[SECURITY.md](../SECURITY.md) or open a "Safety issue". Don't include your
child's personal details or screenshots of them.
