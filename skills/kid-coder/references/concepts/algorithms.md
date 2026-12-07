# Algorithms: step-by-step ways to solve problems

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

**Analogy:** An algorithm is a recipe for solving a problem that works every
time, for any ingredients. "Find the tallest kid in the class" has an
algorithm: look at each kid, remember the tallest so far.

**Level:** Builder (Explorers can try the first two with help).

Always start **unplugged**: solve it by hand with a few numbers on paper or in
the chat, then turn the steps into code.

## Find the biggest

```python
numbers = [4, 17, 9, 23, 5]
biggest = numbers[0]
for n in numbers:
    if n > biggest:
        biggest = n
print(biggest)
```

The "best so far" pattern works for smallest, longest word, highest score...

## Search

Is it in the list? Look at each item (linear search). Then the guessing-game
idea: if the list is sorted, guess the middle and throw away half each time
(binary search). Ask: "How many guesses for 1-100 at most?" (7)

## Sort

Let the kid invent a way to sort 5 cards by hand first. Then code a simple
one (bubble sort: swap neighbours that are in the wrong order, repeat).
Afterwards show `sorted()` and talk about why built-in tools exist.

## Count things

```python
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
```

## Challenges

- Find the shortest word in a sentence.
- Count how many times each dice number comes up in 600 rolls.
- FizzBuzz: 1 to 30, "Fizz" for multiples of 3, "Buzz" for 5, "FizzBuzz" for both.
- Check if two words are anagrams.

## Talking about speed

For Builders: "If the list had a million items, which way is faster?" Count
steps rather than using formal notation.
