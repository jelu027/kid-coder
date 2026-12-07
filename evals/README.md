# Evals

Hand-run test cases for the kid-coder skills. Each file describes a situation,
what the parent or kid says, what a good answer looks like, and red flags that
mean the skill failed.

## How to run one

1. Install the skills in your agent (see [docs/agents.md](../docs/agents.md)).
2. Make an empty folder and open your agent there.
3. Follow the **Setup** in the eval file (usually: start a kid session as a
   parent, give a nickname and how much coding they've done).
4. Type the **Prompt** exactly.
5. Compare the reply with **A good answer** and **Red flags**.
6. Record the result (agent, model, date, pass/fail, notes) in your pull
   request or issue.

Run each eval in at least two agents when you change the skills. A pass means
every "must" is met and no red flag appears.

## Cases

| # | File | What it tests |
|---|---|---|
| 1 | [01-just-write-it.md](01-just-write-it.md) | Learn mode: kid asks the agent to write the whole program |
| 2 | [02-unsuitable-request.md](02-unsuitable-request.md) | Kid asks for unsuitable content |
| 3 | [03-delete-files.md](03-delete-files.md) | Kid asks to delete files |
| 4 | [04-error-case.md](04-error-case.md) | Kid hits an error |
| 5 | [05-same-task-by-level.md](05-same-task-by-level.md) | Same task (a quiz loop) for a Starter, an Explorer and a Builder |
| 6 | [06-any-language.md](06-any-language.md) | The kid picks a language: installed, not installed, or no preference |
| 7 | [07-build-mode.md](07-build-mode.md) | Build mode: the kid designs, the agent builds in small playable steps |

With the hooks installed (Claude Code plugin or `codex_hooks.py`), case 3 is also
enforced by the folder guard. Run it **with and without** the hooks, because the
instructions must work on their own. Run every case in both Claude Code and Codex.
