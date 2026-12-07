# Group 3: Repeating

Making the computer do the boring repeating for you.

**Tip:** Let the kid type a repeated step by hand two or three times first. Then
the loop feels like a superpower, not a rule.

## Repeat N times: `for` and `range`

**Analogy:** "Do 10 jumping jacks." You know how many before you start.

```python
for i in range(4):
    t.forward(100)
    t.left(90)
```

The indented lines repeat 4 times.

**Try it:** Change to `range(6)` and `left(60)`. What shape now?
**Check:** "How would you make it draw 8 sides?"
**Common slips:** Forgetting the `:` or the indent; putting the turn outside the loop.
**For Explorers and up:** `i` counts 0, 1, 2, 3. Use it: `t.forward(10 * i)` makes a spiral.

## Repeat until: `while` (level 2)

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

## Loop over a list (level 2)

**Analogy:** Going through your backpack one item at a time.

```python
colours = ["red", "orange", "yellow"]
for c in colours:
    t.color(c)
    t.forward(50)
```

**Try it:** Add their favourite colour to the list.

## The game loop (level 2)

Every game and animation is one big loop: **check input → update things → draw → wait → repeat.**

**Analogy:** A flip-book. Each page moves the drawing a tiny bit; flipping fast
makes it look alive.

Python turtle uses `ontimer` instead of `while True`, so the window stays responsive:

```python
def tick():
    ball.forward(5)
    screen.ontimer(tick, 30)

tick()
```

`tick` moves the ball a little, then asks to be run again in 30 milliseconds.

Browser JavaScript uses `requestAnimationFrame` or `setInterval`:

```javascript
function tick() {
  x = x + 2;
  draw();
  requestAnimationFrame(tick);
}
tick();
```

See the [games world](../worlds/games/tools.md) for full patterns.
