# Art and animation: tools

Nothing to install.

| Tool | Needs | Best for |
|---|---|---|
| Python turtle | Python 3 | Shapes, patterns, spirals, stamps (Starter+) |
| Python tkinter canvas | Python 3 | Pixel art grids, paint-by-click (Explorer+) |
| HTML + JavaScript canvas | Any browser | Animation, generative art (Explorer+) |

## Run it

- Python: `python3 art.py` (macOS/Linux) or `python art.py` / `py art.py` (Windows).
- Browser: double-click `art.html`; refresh after saving.

## Turtle basics (first 10 minutes)

```python
import turtle
t = turtle.Turtle()
t.forward(100)
t.left(90)
turtle.done()
```

Then add, one at a time: `t.color("purple")`, `t.pensize(5)`, `t.speed(0)`,
`t.circle(50)`, `t.penup()` / `t.pendown()`, `t.begin_fill()` / `t.end_fill()`,
`turtle.bgcolor("black")`.

`turtle.done()` stays the **last line**, so new code goes above it.

## Pattern: any shape

```python
sides = 6
for i in range(sides):
    t.forward(80)
    t.left(360 / sides)
```

Great Explorer discovery: "Why 360?"

## Pattern: random confetti

```python
import random
t.speed(0)
for i in range(50):
    t.penup()
    t.goto(random.randint(-250, 250), random.randint(-250, 250))
    t.pendown()
    t.dot(random.randint(5, 30), random.choice(["red", "gold", "deepskyblue", "violet"]))
```

## Pattern: click to stamp

```python
screen = turtle.Screen()
def stamp_star(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()
    for i in range(5):
        t.forward(30)
        t.right(144)
screen.onclick(stamp_star)
```

## Pattern: bouncing ball animation

```python
screen = turtle.Screen()
screen.tracer(0)
ball = turtle.Turtle("circle")
ball.penup()
dx = 4

def tick():
    global dx
    ball.setx(ball.xcor() + dx)
    if abs(ball.xcor()) > 280:
        dx = -dx
    screen.update()
    screen.ontimer(tick, 20)

tick()
turtle.done()
```

## Pattern: browser animation (Explorer+)

```html
<canvas id="c" width="400" height="300"></canvas>
<script>
  const ctx = document.getElementById("c").getContext("2d");
  let x = 0;
  function frame() {
    ctx.fillStyle = "rgba(255,255,255,0.2)";
    ctx.fillRect(0, 0, 400, 300);
    ctx.fillStyle = "hotpink";
    ctx.beginPath();
    ctx.arc(x, 150, 20, 0, Math.PI * 2);
    ctx.fill();
    x = (x + 3) % 400;
    requestAnimationFrame(frame);
  }
  frame();
</script>
```

## Saving their art

- Turtle: take a screenshot (the parent can help). Don't add libraries to export images.
- Browser: right-click the canvas → "Save image as".

## Starter files

`templates/starter-files/art-and-animation/`.

## Avoid in v1

Pillow, p5.js from a CDN, matplotlib, or anything downloaded. The browser
version must not load scripts from the internet.
