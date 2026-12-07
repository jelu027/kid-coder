# State: what the program remembers

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

**Analogy:** A scoreboard at a match. It shows the score, the time left and
who's winning right now. When something happens, the scoreboard changes.
State is the program's scoreboard.

**Level:** 2 (lists and dictionaries: 3). **Worlds:** games, stories.

## Start with one number

```python
score = 0
score = score + 1
print("Score:", score)
```

## Ask "what does it need to remember?"

Before adding a feature, ask the kid (great for Explorers and up):
- "What does the game need to remember?" → score, lives, level, where the player is
- "When does each thing change?" → coin touched, enemy hit, door opened

Write the answers as variables at the top of the file.

## State in functions (Python)

In some languages a function needs permission to change a variable from the top
of the file. In Python that's `global`:

```python
score = 0

def got_coin():
    global score
    score = score + 1
```

This is a common surprise (`UnboundLocalError`). For Starters, just show it as "the
magic word that lets the function change the scoreboard."

## Showing state on screen

Turtle:

```python
pen.clear()
pen.write("Score: " + str(score), font=("Arial", 18, "bold"))
```

Browser:

```javascript
document.getElementById("score").textContent = "Score: " + score;
```

## Lists and dictionaries (Explorer and up)

When there's a lot to remember (a to-do list, an inventory, many players),
keep it in a list or dictionary. See [lists-and-dictionaries.md](lists-and-dictionaries.md),
and [files.md](files.md) to remember it between runs.

## Common slips

- Resetting state by accident inside a loop (`score = 0` inside the game loop).
- Forgetting to update the display after changing the score.
- Mixing text and numbers: `"Score: " + score` → use `str(score)`.
