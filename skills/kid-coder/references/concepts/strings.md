# Text (strings)

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

**Analogy:** A string is a necklace of letters. You can join necklaces, count
the beads, or look at one bead.

**Level:** Starter (joining, length), Explorer (slicing, methods).

## Making and joining

```python
food = "pizza"
print("I love " + food + "!")
```

Everything in quotes is text. `+` joins text together.

**Try it:** Change the food. Then try `print(food * 3)`. What happens?

## Text and numbers don't mix by themselves

```python
age_next_year = 10 + 1
print("Next year I'll be " + str(age_next_year))
```

`str()` turns a number into text. `int()` turns text like `"7"` into a number.
`input()` always gives text, so `int(input("How many? "))` gets a number.

For Explorers and up, f-strings are easier:

```python
print(f"{food} costs {3 * 2} coins")
```

## Useful tricks

```python
word = "banana"
print(len(word))        # 6 letters
print(word.upper())     # BANANA
print(word[0])          # b  (counting starts at 0)
print(word[1:4])        # ana
print("nan" in word)    # True
```

Introduce one at a time, when a project needs it.

## Challenges

- Starter: ask for a name and print it in capitals.
- Explorer: print a name backwards (`name[::-1]`), then check if a word is a palindrome.
- Builder: count the vowels in a sentence.

## Common slips

- Forgetting quotes: `print(Hello)` is a NameError.
- Mixing quote types: `"Hello'`.
- `"5" + 5` is a TypeError. Turn one into the other first.
