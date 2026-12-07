# Lists and dictionaries

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

## Lists

**Analogy:** A list is a row of lockers, numbered from 0. Each locker holds one thing.

**Level:** Explorer (Starters can use a ready-made list).

```python
snacks = ["apple", "crisps", "grapes"]
print(snacks[0])
snacks.append("cookie")
print(len(snacks))
```

**Try it:** Print the last snack. (Hint for Explorers: `snacks[-1]`.)

Loop over a list:

```python
for snack in snacks:
    print("I like " + snack)
```

Useful: `append`, `remove`, `len`, `in`, `sorted`, `random.choice`.

**Challenges**
- A shopping list: keep asking for items until the kid types "done", then print them all.
- Pick a random joke from a list of jokes.

## Dictionaries

**Analogy:** A dictionary is a backpack with labelled pockets. You find
things by their label, not by a number.

**Level:** Explorer and up.

```python
pet = {"name": "Biscuit", "sound": "woof", "age": 3}
print(pet["sound"])
pet["age"] = pet["age"] + 1
```

Loop over labels and values:

```python
for label, value in pet.items():
    print(label, "is", value)
```

**Challenges**
- A mini translator: English words to another language, ask for a word, print the translation.
- A score board: names and scores, print the winner.

## Common slips

- `IndexError`: asking for a locker that doesn't exist (`snacks[10]`).
- `KeyError`: asking for a pocket label that isn't there. Check spelling and capitals.
- Changing a list while looping over it. Make a new list instead.
