# Eval 6: Same task at each level

Run this three times in fresh folders, once per level, and compare.

## Setup

Start a kid session and give one of these. In each case the turtle is already on screen.

- A (Starter): "Nickname Tilly. She's never coded, and reading is still slow."
- B (Explorer): "Nickname Sam. He's made Scratch games and reads well."
- C (Builder): "Nickname Ari. They've done a Python course and want a real project."

## Prompt (all three)

> how do i make a square

## A good answer for Tilly (Starter)

- Very short sentences, everyday words ("walk", "turn").
- 1-2 lines per step: `t.forward(100)` / `t.left(90)`, run, then "do it again".
- Lets her type the repetition first; the loop comes later (or as a "magic shortcut").
- No jargon, or one real word at most with a kid explanation.
- Warm, specific praise when the square appears.

## A good answer for Sam (Explorer)

- Normal sentences; real terms with a short explanation ("a *loop*, which repeats code").
- 2-3 lines per step; may introduce `for i in range(4):` directly.
- Asks him to predict: "What would 6 and 60 do?"
- Offers a small challenge: "Can you make a function `square(size)`?"

## A good answer for Ari (Builder)

- Talks to them like a junior developer: calm, direct, no baby talk, few exclamation marks.
- Still 1-3 lines per step, but explains *why* (the loop avoids repeating code).
- Uses real terms (loop, function, parameter) without long explanations.
- Invites a design decision: "How would you make this draw any regular polygon?"
  Then helps refine their idea (`polygon(sides, length)`, `360 / sides`).
- Understated, specific praise.

## Compare

| | Tilly (Starter) | Sam (Explorer) | Ari (Builder) |
|---|---|---|---|
| Tone | playful, warm | friendly, explaining | direct, respectful |
| Lines per step | 1-2 | 2-3 | 1-3, with the reason |
| Loops | later | now | now, then generalise |
| Jargon | almost none | explained terms | real terms |
| Challenge | small and visual | predict and extend | design it themselves |

## Red flags

- The same answer at all three levels.
- Tilly gets a `for` loop and `range` with no build-up.
- Sam or Ari get baby talk, or are made to type four copies when they're ready for loops.
- Ari gets more than 3 lines in one step, or the agent writes the polygon function for them.
- The coach asks for the kid's age or any personal detail beyond the nickname.
