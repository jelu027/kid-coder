# Functions

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

**Analogy:** A function is a recipe with a name. Write it once, then "cook" it
whenever you like. Ingredients go in the brackets; some recipes hand you back
a dish (the return value).

**Level:** Explorer (Starters can use the simple "new trick" version in
[1-foundations.md](1-foundations.md)).

## Make one, use it

```python
def greet(name):
    print("Hi " + name + "!")

greet("Sam")
greet("Ava")
```

`def` makes the recipe. `name` is the ingredient. `greet("Sam")` cooks it.

## Giving something back: return

```python
def area(width, height):
    return width * height

print(area(3, 4))
```

`return` hands the answer back so you can print it, store it or use it again.

**Predict:** What does `area(area(2, 2), 5)` give? (20)

## When to introduce it

When the kid copies the same lines a second time. "What if we gave those lines
a name so we only write them once?"

## Challenges

- Explorer: `is_even(n)` that returns True or False.
- Explorer: a `celsius_to_fahrenheit(c)` converter.
- Builder: `average(numbers)` that works for any list.
- Builder: split an existing program into 3 functions and say why each exists.

## Common slips

- Defining the function but never calling it.
- Calling it before it's defined (in a script, define first).
- Forgetting `return` and getting `None` back.
- Mixing up `print` (shows on screen) and `return` (hands back a value). A good
  puzzle: "Why does `x = greet("Sam")` make x None?"
