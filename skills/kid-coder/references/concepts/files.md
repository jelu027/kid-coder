# Files: remembering things

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

**Analogy:** Variables are like writing on a whiteboard: when the program
ends, it's wiped. A file is a notebook: it's still there tomorrow.

**Level:** Builder (Explorers once they're comfortable with lists).

Only read and write files **inside the project folder**.

## Write and read text

```python
with open("notes.txt", "w") as f:
    f.write("Remember to feed the fish\n")

with open("notes.txt") as f:
    print(f.read())
```

`"w"` writes (replaces the file). `"a"` adds to the end. No letter means read.
`with` closes the notebook for you.

## Save and load with JSON

Good for lists and dictionaries (high scores, settings, a to-do list):

```python
import json

with open("scores.json", "w") as f:
    json.dump({"Maya": 12, "Sam": 9}, f)

with open("scores.json") as f:
    scores = json.load(f)
```

## The first-run problem

The file doesn't exist the first time. A gentle introduction to errors you
expect:

```python
try:
    with open("scores.json") as f:
        scores = json.load(f)
except FileNotFoundError:
    scores = {}
```

## Challenges

- A diary program: each run adds a line with the date (`import datetime`).
- A to-do list that remembers its items between runs.
- A high score that's saved when beaten.

## Common slips

- Using `"w"` when they meant `"a"` (the old notes disappear).
- Forgetting `\n`, so everything ends up on one line.
- Opening a path outside the project folder. Keep filenames simple.
