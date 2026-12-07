# Coordinates: x and y

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

**Analogy:** A treasure map grid, or the game Battleship. "Go 3 across and 2 up."
**x** is across (left-right). **y** is up-down.

**Level:** 1. **Worlds:** games, art.

## Turtle: the middle is (0, 0)

```python
t.goto(100, 50)
```

- x bigger → further right. x negative → left.
- y bigger → **up**. y negative → down.
- The window is roughly -300 to 300 across and -300 to 300 up-down (depends on size).

**Try it:** "Put the turtle in the top-right corner. Guess the numbers first!"

Lift the pen to move without drawing:

```python
t.penup()
t.goto(-200, 0)
t.pendown()
```

## Browser canvas: the top-left is (0, 0)

```javascript
ctx.fillRect(50, 100, 40, 40);
```

- x bigger → right.
- y bigger → **down**. This surprises kids, so turn it into a puzzle:
  "Why did the ball fall when we added to y?"

## Movement is changing coordinates

```python
x = x + 5   # move right
y = y - 5   # move down (turtle)
```

## Hitting things (collisions)

Simplest test: are two things close?

```python
if player.distance(coin) < 20:
    print("Got it!")
```

Staying inside the window:

```python
if ball.xcor() > 280 or ball.xcor() < -280:
    speed_x = -speed_x   # bounce
```

## Check question

"If the turtle is at (0, 0) and goes to (0, 100), which way did it move?"
