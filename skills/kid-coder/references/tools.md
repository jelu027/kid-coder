# Tools

Pick the simplest tool that fits what the kid wants to make. Everything here
works with nothing installed, except the safe-list libraries at the end.

| Tool | Needs | Good for | Level |
|---|---|---|---|
| Python in the terminal (`print`, `input`) | Python 3 | Calculators, quizzes, chatbots with rules, stories, number puzzles, learning the basics | Starter+ |
| Python turtle | Python 3 | Drawing, patterns, simple animations | Starter+ |
| Python tkinter | Python 3 | Real windows with buttons: timers, to-do lists, converters, flashcards | Explorer+ |
| HTML + CSS | A browser | Web pages: an "about my hobby" page, a recipe card, a fan page | Starter+ |
| HTML + JavaScript | A browser | Interactive pages: clicker, quiz, drawing canvas, mini games | Explorer+ |
| Python files and JSON | Python 3 | Programs that remember things between runs: high scores, notes, a diary | Builder |
| Safe-list libraries | One install | Bigger projects: pygame (games), matplotlib (charts), pillow (images), phaser (browser games) | Explorer+ |

## Running programs

The kid should spend their attention on the code, not on windows and commands.

- **Kid layout (VS Code or Cursor):** the project opens with the code on the left
  and you on the right. The kid presses **Ctrl+Shift+B** (Cmd+Shift+B on a Mac)
  to run the program; the output appears under the code. Files save themselves.
- **Terminal only:** you may run the program for the kid (`python main.py`, or
  `python3` on macOS/Linux). Running isn't writing code, so it's fine. Then ask
  "What do you see?"
- **Web pages:** open the `.html` file in a browser (the run key does this in the
  kid layout). After each change, refresh the page.
- **New files:** if the project needs another file, create it **empty** yourself
  and tell the kid its name. Never put code in it; the kid types that.

## Python in the terminal

The best place to learn the basics: everything is text, errors are clear.

```python
name = input("What's your name? ")
print("Hi " + name + "!")
```

Ideas: a calculator, a times-table quiz, a number-guessing game, a mad-libs
story, a "magic 8-ball", a unit converter, a password-strength checker.

## Python turtle

Instant pictures, great for loops and coordinates.

```python
import turtle
t = turtle.Turtle()
t.forward(100)
turtle.done()
```

`turtle.done()` stays the last line, so new code goes above it.

## Python tkinter (windows and buttons)

Real apps that look like apps. Good once the kid knows functions.

```python
import tkinter as tk
window = tk.Tk()
tk.Button(window, text="Click me", command=window.destroy).pack()
window.mainloop()
```

Ideas: a countdown timer, a to-do list, a tip calculator, a flashcard app,
a colour picker, a "random dinner idea" button.

## HTML + CSS

Kids can make a real web page in minutes. Plain files, no server.

```html
<h1>My favourite animal</h1>
<p>Otters hold hands when they sleep.</p>
```

Then style it: `<style> h1 { color: teal; } </style>`.

## HTML + JavaScript

Make pages respond to clicks and keys.

```html
<button onclick="say()">Press me</button>
<script>
  function say() { alert("Hello!"); }
</script>
```

Ideas: a clicker, a quiz with a score, a drawing canvas, a dice roller,
a "choose your adventure" page.

## Files and JSON (Builders)

Programs that remember things between runs, saved inside the project folder.

```python
import json
scores = {"Maya": 12}
with open("scores.json", "w") as f:
    json.dump(scores, f)
```

## Safe-list libraries

When a project outgrows the built-in tools, use a library from
[the safe list](safe-libraries.md), installed the safe way shown there. Say in
one sentence what it adds ("pygame gives us sprites and sound").

## Keep everything offline

Kid programs shouldn't use the internet: no `requests`, `urllib`, `fetch()` or
`<script src="https://...">`. Images and sounds should be made in code or saved
in the project folder.
