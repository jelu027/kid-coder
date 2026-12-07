# Group 1: Foundations

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

The ideas almost every first program uses. Teach each one when the project needs it.

## Sequence: code runs top to bottom

**Analogy:** A recipe. You do step 1, then step 2. Mix the eggs before you bake the cake.

```python
print("Ready...")
print("Set...")
print("GO!")
```

**Try it:** Swap two lines. What changes?
**Check:** "Which line runs first?"
**Common slip:** Using something before it's made (a variable on line 5 that's
created on line 8).

## Commands and the bit in brackets

**Analogy:** Giving orders to a robot. The command is the action; the bit in
brackets is the detail: *say* (what?), *round* (which number?).

```python
print("Hello!")
print(round(3.7))
```

`print` and `round` are commands. The bit in the brackets tells them what to
work on. For Explorers and Builders, you can call it an *argument*.

**Try it:** Print your own message. What does `round(2.5)` give?
**Common slips:** Missing brackets (`print "hi"`), capital letters (`Print`).

## Text vs numbers

**Analogy:** A name tag vs a price tag. Text is words in quotes. Numbers are for maths.

```python
print("5" + "5")
print(5 + 5)
```

**Predict:** What does each line print? (`55` and `10`)
**Check:** "Why did the first one give 55?"
**Common slip:** `input()` always gives text. Use `int(input(...))` for numbers.

## Variables: named boxes

**Analogy:** A box with a label. Put something inside, use it later, swap it for
something new.

```python
lives = 3
print(lives)
```

Changing it:

```python
lives = lives - 1
```

"Take what's in the box, subtract 1, put it back." For Starters, say exactly that.

**Naming:** short, lowercase, no spaces (`player_name`, not `Player Name`).
**Check:** "How would you make a box called `coins` with 10 inside?"

## Input and output: talking to the player

**Analogy:** `print` is the computer talking. `input` is the computer listening.

```python
name = input("What's your hero called? ")
print("Welcome, " + name + "!")
```

**Try it:** Run it and type a silly name.
Keep inputs harmless: names of heroes, favourite colours, numbers. Not real
personal info.

## Making your own commands (functions, Explorer)

Introduce when the kid is copying the same lines over and over.

**Analogy:** Teaching the robot a new trick with a name. After that, you just say
the name.

```python
def star():
    for i in range(5):
        t.forward(50)
        t.right(144)

star()
```

`def` means "here's a new trick called star". The indented lines are the trick.
`star()` does the trick.

**Try it:** Move the turtle and call `star()` again.
**Next (Explorers and up):** Add a value in the brackets: `def star(size):`.
**Common slips:** Forgetting the `:`, forgetting to indent, defining but never calling it.
