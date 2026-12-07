# Python

**Good for:** learning in general, quizzes, calculators, stories, tools, windows
with tkinter, drawings with turtle, data and charts. **Easiest level:** Starter.

## Installed?

`python --version` (Windows) or `python3 --version` (macOS/Linux). Needs 3.8+.
Install (parent, outside kid mode): python.org.

## Run

```
python main.py        (Windows)
python3 main.py       (macOS / Linux)
```

Kid layout: Ctrl+Shift+B.

## Basics

```python
print("Hello!")                      # show text
name = input("What's your name? ")   # ask (always gives text)
age = int(input("How old is your pet? "))  # text -> number
if age > 10:
    print("A wise old pet!")
else:
    print("Still young!")
for i in range(3):                   # repeat 3 times
    print("Hip hip hooray!")
def greet(who):                      # a function
    return "Hi " + who
```

Blocks are made by **indenting** (4 spaces) after a line ending in `:`.

## Beginner errors in plain words

| Python says | Plain words |
|---|---|
| `SyntaxError: expected ':'` | The `if`/`for`/`def` line needs a colon at the end. |
| `IndentationError` | The spaces at the start of a line are wrong. |
| `NameError: name 'x' is not defined` | Python doesn't know that name: typo, capital letter, or made later. |
| `TypeError: can only concatenate str (not "int") to str` | Gluing words and a number: use `str(n)` or an f-string. |
| `ValueError: invalid literal for int()` | Expected a number but got letters. |

More in [error-puzzles.md](../error-puzzles.md).

## Good first projects

Times-table quiz, calculator, magic 8-ball, password checker, number guessing,
turtle patterns, a tkinter timer.

## Tools inside Python

Terminal programs, `turtle` (drawing), `tkinter` (windows and buttons), `json`
(saving). Safe-list libraries: pygame, pgzero, arcade, pillow, matplotlib, rich.
