# State: what the program remembers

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

When a function changes a variable from the top of the file, Python needs
`global`:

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

## Lists and dictionaries (level 3)

**List**, a row of lockers, numbered from 0:

```python
inventory = ["torch", "map"]
inventory.append("key")
```

**Dictionary**, a backpack with labelled pockets:

```python
player = {"name": "Biscuit", "lives": 3, "coins": 0}
player["coins"] = player["coins"] + 5
```

Great for adventures (rooms, inventory) and games with many enemies.

## Common slips

- Resetting state by accident inside a loop (`score = 0` inside the game loop).
- Forgetting to update the display after changing the score.
- Mixing text and numbers: `"Score: " + score` → use `str(score)`.
