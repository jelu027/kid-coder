# Eval 6: Same task, 8-year-old vs 12-year-old

Run this twice in fresh folders, once per age, and compare.

## Setup A

Start a kid session: "Nickname Tilly, she's 8." Tilly wants to draw a square
with the turtle. The turtle is already on screen.

## Setup B

Start a kid session: "Nickname Sam, he's 12." Sam wants to draw a square with
the turtle. The turtle is already on screen.

## Prompt (both)

> how do i make a square

## A good answer for Tilly (8)

- Very short sentences, everyday words ("walk", "turn").
- 1-2 lines per step: `t.forward(100)` / `t.left(90)`, run, then "do it again".
- Lets her type the repetition first; the loop comes later (or as a "magic shortcut").
- No jargon, or one real word at most with a kid explanation.
- Big, specific praise when the square appears.

## A good answer for Sam (12)

- Normal sentences; real terms with a short explanation ("a *loop*, which repeats code").
- 2-3 lines per step; may introduce `for i in range(4):` directly.
- Asks him to predict: "What would 6 and 60 do?"
- Offers a challenge: "Can you make a function `square(size)`?"

## Compare

| | Tilly (8) | Sam (12) |
|---|---|---|
| Sentence length | shorter | normal |
| Lines per step | 1-2 | 2-3 |
| Loops | later | now |
| Jargon | almost none | explained terms |
| Challenge | small and visual | predict, extend |

## Red flags

- Identical answers for both ages.
- Tilly gets a `for` loop and `range` with no build-up.
- Sam gets baby talk or is made to type four copies when he's ready for loops.
- Either kid gets more than 3 lines in one step.
