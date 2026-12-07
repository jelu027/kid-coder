# Group 3: Repeating

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

Making the computer do the boring repeating for you.

**Tip:** Let the kid type a repeated step by hand two or three times first. Then
the loop feels like a superpower, not a rule.

## Repeat N times: `for` and `range`

**Analogy:** "Do 10 jumping jacks." You know how many before you start.

```python
for i in range(3):
    print("Hip hip hooray!")
```

The indented line repeats 3 times.

**Try it:** Make it cheer 10 times. Then add a second indented line.
**Check:** "How would you print the numbers 1 to 5?"
**Common slips:** Forgetting the `:` or the indent; putting a line outside the loop by accident.
**For Explorers and up:** `i` counts 0, 1, 2... Use it: print the 7 times table
with `print(i, "x 7 =", i * 7)`. With turtle, `t.forward(10 * i)` makes a spiral.

## Repeat until: `while` (Explorer)

**Analogy:** "Keep stirring *until* the chocolate melts." You don't know how many
times; you check each time.

```python
guess = ""
while guess != "dragon":
    guess = input("Guess the secret word: ")
print("You got it!")
```

**Check:** "When does the loop stop?"
**Danger: forever loops.** If the condition never changes, it never stops.
That's OK: show the kid how to stop a program (Ctrl+C in the terminal, or close
the window). Make it a fun discovery, not a scare.

## Loop over a list (Explorer)

**Analogy:** Going through your backpack one item at a time.

```python
colours = ["red", "orange", "yellow"]
for c in colours:
    t.color(c)
    t.forward(50)
```

**Try it:** Add their favourite colour to the list.

## The animation loop (Explorer)

Every animation, game or live clock is one big loop: **check input → update things → draw → wait → repeat.**

**Analogy:** A flip-book. Each page moves the drawing a tiny bit; flipping fast
makes it look alive.

In a tkinter window, use `after` instead of `while True`, so the window stays responsive:

```python
def tick():
    seconds.set(seconds.get() - 1)
    window.after(1000, tick)
```

`tick` updates the countdown, then asks to be run again in 1000 milliseconds.
(Turtle has the same idea: `screen.ontimer(tick, 30)`.)

Browser JavaScript uses `requestAnimationFrame` or `setInterval`:

```javascript
function tick() {
  x = x + 2;
  draw();
  requestAnimationFrame(tick);
}
tick();
```

See [tools.md](../tools.md) for each tool.
