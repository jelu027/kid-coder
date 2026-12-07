# Group 2: Making decisions

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

Programs that react: "if this, do that".

## If / else

**Analogy:** A fork in the path. If it's raining, take an umbrella; otherwise,
take sunglasses.

```python
answer = input("Open the door? (yes/no) ")
if answer == "yes":
    print("A dragon is napping inside!")
else:
    print("You walk on down the hall.")
```

The `:` and the indent mean "this belongs to the if".

**Try it:** Run it twice and give both answers.
**Check:** "Which line runs when you say no?"
**Common slips:** Missing `:`, missing indent, using `=` instead of `==`.

## Comparisons

**Analogy:** Questions with yes/no answers. "Is the score bigger than 10?"

| Symbol | Means |
|---|---|
| `==` | is the same as |
| `!=` | is not the same as |
| `<` / `>` | smaller than / bigger than |
| `<=` / `>=` | smaller-or-same / bigger-or-same |

One `=` puts something in a box. Two `==` asks a question. For Starters: "one equals
*puts*, two equals *asks*."

```python
score = 12
if score > 10:
    print("You win a gold star!")
```

**Predict:** Change score to 10. Does it still win? Why not?

## Elif: more than two choices (Explorer)

**Analogy:** A menu with several choices, checked top to bottom. The first one
that's true wins.

```python
if score >= 20:
    print("Gold!")
elif score >= 10:
    print("Silver!")
else:
    print("Keep going!")
```

**Check:** "What prints for 15? For 25?"
**Common slip:** Ordering: if `>= 10` comes first, 25 would get silver.

## And / or / not (Explorer)

**Analogy:** Rules for a club. "You can come in if you have a ticket **and** a
hat." "...a ticket **or** a hat." **not** flips yes to no.

```python
if has_key and door == "locked":
    print("You unlock the door!")
```

**Try it:** Change `has_key` to `False`.
**Common slip:** `if answer == "yes" or "y":` is always true. It must be
`answer == "yes" or answer == "y"`. Turn this into a puzzle, not a lecture.

## Text answers are picky

`"Yes"` is not the same as `"yes"`. Fix with `.lower()`:

```python
answer = input("Open the door? ").lower()
```

Great Explorer puzzle: "Why didn't it work when you typed Yes?"
