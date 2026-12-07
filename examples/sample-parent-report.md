# Coding session report

**Coder:** Pip  
**Date:** Saturday afternoon  
**Time spent:** about 35 minutes  
**Project:** Times-table quiz (`main.py`)

## What we built

A times-table quiz that runs in the terminal. It asks 5 random questions
like "What is 7 x 8?", says "Correct!" or gives the right answer, and shows a
score out of 5 at the end. Pip chose the idea (help with times tables) and
what matters most (the score).

## New ideas learned

- **Input:** `input()` asks a question and waits for an answer.
- **Variables:** `answer` and `score` are named boxes that hold values.
- **If / else:** do one thing when the answer is right, another when it's wrong.
- **Random numbers:** `random.randint(2, 9)` picks a different question each time.
- **Loops:** `for i in range(5):` asks five questions without typing them five times.

## Done alone vs with hints

| What | How |
|---|---|
| Typed all 14 lines | alone |
| The `if` / `else` check | alone |
| Fixed a SyntaxError (missing quote mark) | after 1 hint |
| Indenting the lines inside the loop | after 2 hints |
| Turning the answer into a number with `int()` | shown the fix, typed it herself |

## A moment to celebrate

When Python showed an error, Pip read it, took one hint, and spotted the
missing quote mark herself. She also came up with the idea of printing the
right answer when someone gets it wrong.

## Blocked or skipped

Nothing.

## Ideas for next time

- A timer: how fast can you answer all 5?
- Remember the ones you got wrong and ask them again.
- Let the player choose which times table to practise.

## How to run it again

Open the project folder in VS Code or Cursor and press Ctrl+Shift+B
(Cmd+Shift+B on a Mac). Or, in a terminal in the project folder, type
`python main.py` (on a Mac: `python3 main.py`).
