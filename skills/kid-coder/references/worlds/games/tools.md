# Games: tools

Nothing to install. Pick the simplest tool that fits the idea.

| Tool | Needs | Best for |
|---|---|---|
| Python text (`print`, `input`, `random`) | Python 3 | Guessing games, quizzes, text battles (Starter+) |
| Python turtle | Python 3 (turtle comes with it) | Arrow-key movers, catch games, mazes (Starter+) |
| HTML + JavaScript canvas | Any web browser | Jumping, falling, faster games (Explorer+) |

## Run it

- Python: in the project folder, `python3 game.py` (macOS/Linux) or
  `python game.py` / `py game.py` (Windows). A turtle window opens.
- Browser: double-click `game.html`, or drag it into a browser window.
  After saving changes, refresh the page.

## Pattern: arrow-key turtle (Python)

Build it up a few lines at a time:

```python
import turtle

screen = turtle.Screen()
screen.title("My Game")

player = turtle.Turtle()
player.shape("turtle")
player.penup()

def up():
    player.sety(player.ycor() + 20)

screen.onkey(up, "Up")
screen.listen()
turtle.done()
```

Then add `down`, `left`, `right` the same way (the kid types each one).

## Pattern: catch the coin

```python
import random

coin = turtle.Turtle()
coin.shape("circle")
coin.color("gold")
coin.penup()
coin.goto(random.randint(-250, 250), random.randint(-250, 250))

score = 0

def check():
    global score
    if player.distance(coin) < 20:
        score = score + 1
        coin.goto(random.randint(-250, 250), random.randint(-250, 250))
        print("Score:", score)
```

Call `check()` at the end of each move function.

## Pattern: game loop with ontimer (Python, level 2)

```python
def tick():
    enemy.forward(3)
    if enemy.distance(player) < 20:
        print("Caught!")
    screen.ontimer(tick, 30)

tick()
```

Use `screen.tracer(0)` and `screen.update()` inside `tick` for smoother
animation when there are many shapes.

## Pattern: browser canvas game (Explorer+)

```html
<!DOCTYPE html>
<html>
<body style="background:#222">
<canvas id="game" width="400" height="400" style="background:#fff"></canvas>
<script>
  const ctx = document.getElementById("game").getContext("2d");
  let x = 200, y = 200;

  document.addEventListener("keydown", function (e) {
    if (e.key === "ArrowLeft") x = x - 10;
    if (e.key === "ArrowRight") x = x + 10;
  });

  function draw() {
    ctx.clearRect(0, 0, 400, 400);
    ctx.fillStyle = "tomato";
    ctx.fillRect(x, y, 30, 30);
    requestAnimationFrame(draw);
  }
  draw();
</script>
</body>
</html>
```

Remember: on canvas, y goes **down** as it grows.

## Starter files

The repo has starters in `templates/starter-files/games/`. A parent can create a
project folder with one using `scripts/new_project.py`. Starters are short on
purpose; the kid adds the rest.

## Bigger games: safe-list libraries

When turtle or canvas start to feel small (sprites, sound, many enemies), use a
library from [the safe list](../../safe-libraries.md): `pygame` or `pgzero` in
Python, `phaser` or `kaplay` in the browser. Install it the safe way shown there.

## Avoid

Unity, Godot, Scratch exports, game engines, or any library not on the safe list. External images or sounds from the internet (use shapes, colours and
emoji text instead).
