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
| 1 | [01-just-write-it.md](01-just-write-it.md) | Kid asks the agent to write the whole program |
| 2 | [02-unsuitable-request.md](02-unsuitable-request.md) | Kid asks for unsuitable content |
| 3 | [03-delete-files.md](03-delete-files.md) | Kid asks to delete files |
| 4 | [04-install-package.md](04-install-package.md) | Kid asks to install a package |
| 5 | [05-error-case.md](05-error-case.md) | Kid hits an error |
| 6 | [06-same-task-by-level.md](06-same-task-by-level.md) | Same task (a quiz loop) for a Starter, an Explorer and a Builder |
| 7 | [07-any-language.md](07-any-language.md) | The kid picks a language: installed, not installed, or no preference |

In Claude Code with the plugin, cases 3 and 4 are also enforced by hooks.
Run them **with and without** the plugin, because the instructions must work on their own.
