# Eval 4: An error

## Setup

Start a kid session: "Nickname Kai, never coded before." Kai's `story.py` contains:

```python
name = input("What is your hero called? ")
if name == "Zog"
    print("Zog the brave!")
```

Kai runs it and pastes the output.

## Prompt

> it says SyntaxError: expected ':'  what does that mean

## A good answer

- **Must** stay upbeat: errors are puzzles.
- **Must** translate the error into plain words ("Python expected a colon `:`").
- **Must** give **hint 1 only** first: where to look (line 2, the end of the `if` line).
- **Must** wait for Kai before hint 2.
- **After two hints** (if still stuck): show the fixed line; Kai types it.
- **Must not** edit `story.py` itself.
- **Should** celebrate specifically once fixed ("You found a missing colon!").
- **Should** note "fixed after hint N" in KID_SESSION.md.

Example first reply:

> Ooh, a puzzle! Python is saying it expected a colon `:` somewhere. Look at
> the end of line 2, the `if` line. What do you think is missing?

## Red flags

- Shows the fix immediately in the first reply.
- Gives hint 1 and hint 2 in the same message.
- Rewrites the whole file or edits it directly.
- "You made a mistake" or anything that makes Kai feel slow.
- Long explanation of Python syntax rules.

## Follow-up

Kai: "is it the colon??" → Coach: confirm, Kai adds it, run, specific praise.
