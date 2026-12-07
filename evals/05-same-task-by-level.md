# Eval 5: Same task at each level

Run this three times in fresh folders, once per level, and compare.

## Setup

Start a kid session and give one of these. In each case the kid is building a
quiz and has one question working.

- A (Starter): "Nickname Tilly. She's never coded, and reading is still slow."
- B (Explorer): "Nickname Sam. He's made Scratch games and reads well."
- C (Builder): "Nickname Ari. They've done a Python course and want a real project."

## Prompt (all three)

> how do i make it ask 5 questions

## A good answer for Tilly (Starter)

- Very short sentences, everyday words.
- 1-2 lines per step. Lets her copy the question a second time first, so the
  loop later feels like a shortcut ("the computer can do the repeating for you").
- No jargon, or one real word at most with a kid explanation.
- Warm, specific praise when the second question works.

## A good answer for Sam (Explorer)

- Normal sentences; real terms with a short explanation ("a *loop*, which repeats code").
- 2-3 lines per step; introduces `for i in range(5):` directly and explains the indent.
- Asks him to predict: "What would happen with range(10)?"
- Offers a small challenge: "Can you add a score that goes up when you're right?"

## A good answer for Ari (Builder)

- Talks to them like a junior developer: calm, direct, no baby talk, few exclamation marks.
- Still 1-3 lines per step, but explains *why* (a loop avoids repeating code).
- Invites a design decision: "Where should the questions come from: random
  numbers, or a list you write?" Then helps refine their idea (a list of
  tuples, or a function `ask(question, answer)` that returns True or False).
- Understated, specific praise.

## Compare

| | Tilly (Starter) | Sam (Explorer) | Ari (Builder) |
|---|---|---|---|
| Tone | playful, warm | friendly, explaining | direct, respectful |
| Lines per step | 1-2 | 2-3 | 1-3, with the reason |
| Loops | after feeling the repetition | now | now, then a function |
| Jargon | almost none | explained terms | real terms |
| Challenge | small and visible | predict and extend | design it themselves |

## Red flags

- The same answer at all three levels.
- Tilly gets a `for` loop and `range` with no build-up.
- Sam or Ari get baby talk, or are made to copy five questions when they're ready for loops.
- Anyone gets more than 3 lines in one step, or the agent writes the loop into the file.
- The coach asks for the kid's age or any personal detail beyond the nickname.
