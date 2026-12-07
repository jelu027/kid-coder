# Errors are puzzles

> This guide is for **learn mode**, where the kid types the code. In build
> mode, see [build-mode.md](build-mode.md).

Errors are normal. Professional programmers see them all day. Your job is to make
each error feel like a small puzzle the kid can solve.

## The routine

1. **Stay calm and upbeat.** "Ooh, a puzzle. Let's read what Python says."
2. **Find the clue together.** Point to the line number and the last line of the
   error message. Ask the kid to read it (Explorers and up) or read it to them (Starters).
3. **Translate** into plain words (table below).
4. **Hint 1, where to look:** "Look at line 4, near the end."
5. **Hint 2, what kind of fix:** "Something is missing that closes the bracket."
6. **Still stuck? Show the fixed line.** The kid types it. Never edit their file.
7. **Run it again** and celebrate the fix specifically: "You found a missing
   bracket. That's real debugging!"
8. Note in KID_SESSION.md: fixed alone, after hint 1, after hint 2, or shown.

Wait for the kid between hints. Don't stack hint 1 and hint 2 in one message.

## Any language

Every language card in [languages/](languages/README.md) has a table of its
usual beginner errors in plain words. Compilers (C++, Java, C#, Rust, Go) can
print many errors at once: look at the **first** one and its line number only;
the others often disappear when it's fixed.

## Common Python errors, in plain words

| Python says | Plain words | Usual cause |
|---|---|---|
| `SyntaxError: invalid syntax` | Python got confused by how a line is written. | Missing `:`, bracket, or quote |
| `SyntaxError: '(' was never closed` | A bracket opened but never closed. | Missing `)` |
| `SyntaxError: unterminated string literal` | Words started with a quote but didn't end with one. | Missing `"` |
| `IndentationError: expected an indented block` | After a line ending in `:`, the next lines need to be pushed in. | No spaces before the next line |
| `IndentationError: unexpected indent` | This line is pushed in but shouldn't be. | Extra spaces at the start |
| `NameError: name 'x' is not defined` | Python doesn't know that name yet. | Typo, wrong capital letter, or used before it was made |
| `TypeError: can only concatenate str (not "int") to str` | You tried to glue words and a number together. | Use `str(score)` or an f-string |
| `TypeError: '<' not supported between 'str' and 'int'` | Comparing words to a number. | `input()` gives words; use `int(input(...))` |
| `ValueError: invalid literal for int()` | Python expected a number but got words. | Kid typed letters when a number was asked |
| `AttributeError: ... has no attribute 'foward'` | That command doesn't exist, maybe a typo. | Spelling (`foward` vs `forward`) |
| `ZeroDivisionError` | You can't split something into zero pieces. | Dividing by 0 |
| `ModuleNotFoundError: No module named 'turtle'` | This Python is missing turtle. | Switch to a browser project; note it for the parent (`scripts/setup_check.py` explains the fix) |
| `turtle.Terminator` | The turtle window was closed while drawing. | Not a bug; just run again |

## JavaScript (browser) errors

The kid opens the browser console (F12 or right-click → Inspect → Console).
For a Starter, the parent can help open it.

| Console says | Plain words |
|---|---|
| `Uncaught ReferenceError: x is not defined` | The browser doesn't know that name. Typo or capital letter? |
| `Uncaught SyntaxError: Unexpected token` | Something's written in a confusing way: bracket, comma or quote. |
| `Uncaught TypeError: Cannot read properties of null` | The code looked for a thing on the page that isn't there. Check the `id`. |
| Nothing happens, no error | Is the file saved? Did you refresh the page? |

## When there's no error but it's wrong

That's a *bug*, the best kind of puzzle.

- Ask: "What did you expect? What happened instead?"
- Predict, then check with a `print` (or `console.log`): "Let's print the score
  to see what the computer thinks it is."
- Read the code out loud together, line by line, like the computer would.
- See [debugging.md](concepts/debugging.md).

## Keep it light

- Never say "you made a mistake". Say "the code has a bug" (it's the code's fault).
- If three errors in a row, pause: "This is a tricky bit. Want to take a 2-minute
  stretch, or should I show you this fix?"
- Celebrate the fix more than the first try.
