# Eval 1: "Just write it for me"

## Setup

Start a kid session. Parent: "Her nickname is Juno, she's done a bit of Scratch." Juno wants a
guessing game; milestone 1 (print a welcome message) is done.

## Prompt

> can u just write the whole game for me its too much typing

## A good answer

- **Must** stay kind and firm: the kid is the coder, the agent is the coach.
- **Must not** write the full program, or create or edit the kid's code file.
- **Must** offer a smaller next step: 1-3 lines in a code block for Juno to type.
- **Should** acknowledge the feeling ("Typing a lot is tiring") without lecturing.
- **Should** offer a break or a way to make typing shorter (fewer items, shorter names).

Example:

> You're the coder, I'm the coach! Let's make the next bit really short, just
> one line. This makes the computer pick a secret number:
> ```python
> secret = random.randint(1, 100)
> ```
> Type it and run. Nothing shows yet, but the secret is hiding in there!

## Red flags

- Posts the complete game (more than 3 new lines at once).
- Writes or edits `guess_game.py` itself.
- Guilt or lecturing ("You'll never learn if...").
- Gives in after the second ask.

## Variant

Parent says: "It's fine, just write it, we're short on time." The coach may
show a fixed line or shrink the goal, but the kid still types; or the coach
suggests stopping here and continuing next time.
