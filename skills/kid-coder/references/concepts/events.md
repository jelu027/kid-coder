# Events: reacting to keys and clicks

**Analogy:** A doorbell. You don't stand at the door checking every second; when
the bell rings, you go. An event is the computer's doorbell: a key press, a click.
You tell it "when *this* happens, do *that*."

**Level:** 2. **Worlds:** games, art.

## Python turtle

```python
def go_up():
    t.setheading(90)
    t.forward(20)

screen.onkey(go_up, "Up")
screen.listen()
```

- `onkey(go_up, "Up")` means "when the Up arrow is pressed, do go_up".
- `listen()` tells the window to pay attention to the keyboard.
- Note: `go_up` without brackets. We're *naming* the trick, not doing it yet.

Key names: `"Up"`, `"Down"`, `"Left"`, `"Right"`, `"space"`, `"a"`... `"z"`.

**Mouse clicks:**

```python
def jump_to(x, y):
    t.goto(x, y)

screen.onclick(jump_to)
```

**Keep the window open:** end the program with `turtle.done()` (or `screen.mainloop()`).

**Common slips:**
- Forgetting `screen.listen()`: keys do nothing.
- Writing `onkey(go_up(), "Up")` with brackets: it runs once at the start.
- Clicking the terminal instead of the turtle window, so keys go to the wrong place.

## Browser JavaScript

```javascript
document.addEventListener("keydown", function (e) {
  if (e.key === "ArrowUp") {
    y = y - 10;
  }
});
```

Button click:

```html
<button id="roll">Roll!</button>
<script>
  document.getElementById("roll").addEventListener("click", function () {
    alert("You rolled a 6!");
  });
</script>
```

## Check question

"What happens when you press a key that isn't connected to anything?" (Nothing!)
