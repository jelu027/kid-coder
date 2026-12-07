# Randomness

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

**Analogy:** Rolling a dice or pulling a name from a hat. You know the
possibilities, but not which one you'll get.

**Level:** 1. **Worlds:** games, art, stories. Kids love it; it makes programs
feel alive with very little code.

## Python

```python
import random

roll = random.randint(1, 6)
print("You rolled", roll)
```

`randint(1, 6)` picks a whole number from 1 to 6. Both ends included.

Pick from a list:

```python
colour = random.choice(["red", "blue", "green", "purple"])
t.color(colour)
```

**Try it:** Run it 5 times. Same every time? (No!)
**Check:** "How would you make a dice with 20 sides?"

## Browser JavaScript

```javascript
let roll = Math.floor(Math.random() * 6) + 1;
```

For Starters, give this as a ready recipe: "this line rolls a dice".
For Explorers and up, unpack it: `Math.random()` gives 0 to almost 1, times 6, chop off the
decimals, add 1.

## Ideas

- Random colours or positions in art (confetti, stars, splatter painting)
- Random enemy spots, random secret number in a guessing game
- Random story endings or fortune-teller answers
- Random compliments generator

## Testing tip (Explorers and up)

Random makes bugs hard to repeat. Use `random.seed(1)` while testing so you get
the same "random" numbers every run, then remove it.
