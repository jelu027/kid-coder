# Classes: making your own types of things

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

**Analogy:** A class is a cookie cutter; objects are the cookies. Each cookie
has the same shape, but its own sprinkles (its own data).

**Level:** Builder.

## A first class

```python
class Pet:
    def __init__(self, name):
        self.name = name
        self.hunger = 5

    def feed(self):
        self.hunger = self.hunger - 1
        print(self.name, "says yum!")
```

```python
biscuit = Pet("Biscuit")
biscuit.feed()
print(biscuit.hunger)
```

- `__init__` runs when a new pet is made. It sets up the pet's own data.
- `self` means "this particular pet".
- `feed` is a method: a function that belongs to every pet.

## When to introduce it

When the kid has several things that each need the same data and actions:
three pets, ten enemies, many bank accounts, a list of to-do items with
due dates. "What if each pet could look after its own hunger?"

## Challenges

- Add a `play()` method that makes the pet hungrier and happier.
- Make two pets and a loop that feeds whichever is hungriest.
- A `BankAccount` with `deposit`, `withdraw` and a rule that you can't go below 0.

## Common slips

- Forgetting `self` in the method definition or before the variable.
- Calling `Pet.feed()` instead of `biscuit.feed()`.
- Typing `__init__` with one underscore on each side.
