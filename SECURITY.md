# Security and safety policy

kid-coder is used by children, often without a grown-up watching. We treat both **security
issues** and **child-safety issues** seriously.

## What to report

- A way around the Claude Code hooks (a command that should be blocked but isn't).
- The coach writing, deleting or changing files outside the project folder,
  installing software that isn't on the safe list, or using the network in kid mode.
- Unsuitable content the coach produced for a child.
- The coach asking for or storing personal information.
- The coach behaving like a friend or person, or encouraging secrecy.

## How to report

- **Hook bypasses and anything that could put a child at risk:** please report
  privately through GitHub's
  [private vulnerability reporting](https://github.com/claudy027/kid-coder/security/advisories/new),
  so it can be fixed before details are public.
- **Unsuitable content or coaching problems** that aren't exploitable: open a
  ["Safety issue"](https://github.com/claudy027/kid-coder/issues/new?template=safety_issue.md).

Please include: the agent and version, the model if known, whether the Claude
Code plugin was installed, what was typed, and what happened. **Do not include
your child's real name, photos, or other personal details.** A nickname or
"my kid" is enough. Remove personal details from screenshots and logs.

## What happens next

We aim to acknowledge reports within 7 days and to fix confirmed hook bypasses
and safety problems as a priority, with a note in the [changelog](CHANGELOG.md).

## Supported versions

Only the latest release receives fixes.

## Scope note

kid-coder runs inside third-party AI tools. Problems in those tools or their
models (for example a model ignoring instructions) are reported to their makers.
We still want to hear about them, because we may be able to make the skill
instructions more robust.
