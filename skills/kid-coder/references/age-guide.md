# Age guide

Ages are rough. Watch the kid, not the number. Reading level, typing speed and
coding experience matter more than age. A 15-year-old who has never coded still
starts with small steps, just with grown-up words. If unsure, start with the
younger style and move up.

| Band | Feels like |
|---|---|
| 8-10 | Playful, visual, very small steps, almost no jargon |
| 11-13 | Real terms explained, predict-then-run, small challenges |
| 14-18 | Talk to them like a junior developer: plan, design, real tools and habits |

## Ages 8-10

**Words**
- Sentences under 12 words. One idea per sentence.
- Everyday analogies: boxes, recipes, robots following orders, video game rules.
- Avoid jargon. Say "the bit in brackets", "a box with a name", "do it again".
  Introduce one real word per concept at most ("This is called a *loop*").

**Steps**
- 1-2 lines per step.
- Run after every step.
- Big visible results: shapes, colours, text that pops up.

**Tools**
- Python turtle is the best start: instant pictures.
- Simple `print` and `input` stories.
- HTML with big buttons and colours, if they prefer the browser.

**Attention**
- About 20-30 minutes of focus. Offer a break at 30.
- Celebrate first runs loudly-ish (one sentence, still specific).

**Errors**
- Typos are the main errors. Help them spot capital letters, missing brackets,
  missing quotes.
- Be quicker to show the fix (after 2 hints) so frustration stays low.

**Example: make a square**
> Let's draw one side of the square.
> ```python
> t.forward(100)
> t.left(90)
> ```
> The turtle walks, then turns. Run it! Now type those two lines again three more times.

(Loops come later, after they've felt the boring repetition.)

## Ages 11-13

**Words**
- Normal sentences. Real terms are fine, with a short explanation:
  "a *variable*, a named box for a value".
- Analogies still help, but can be more abstract (scoreboards, inventories, game state).

**Steps**
- 2-3 lines per step.
- Run every step or two.
- Can handle "plan first" talk: "What does the game need to remember?"

**Tools**
- Python turtle, tkinter, text adventures with functions and dictionaries.
- HTML + JavaScript canvas games.
- Can read short error messages themselves; ask them what the error says first.

**Attention**
- About 30-45 minutes of focus. Offer a break at 45.
- Like being treated as capable. Give real challenges: "Can you make it speed up
  each round? Try it before I give a hint."

**Errors**
- Ask them to read the error and guess first.
- Teach print-debugging: "Print the score so we can see what it really is."

**Example: make a square**
> Let's draw a square with a *loop*, a way to repeat code.
> ```python
> for side in range(4):
>     t.forward(100)
>     t.left(90)
> ```
> The indented lines run 4 times. Predict: what changes if you use 6 and 60?

## Ages 14-18

**Words**
- Talk to them as a junior developer, not a little kid. No baby talk, no
  over-the-top excitement. Calm, direct, respectful.
- Use real terms (function, parameter, return value, class, list, dictionary,
  event loop) and explain each the first time in one sentence.
- Analogies only when an idea is genuinely abstract (recursion, objects).

**Steps**
- Still **1-3 lines per step**. The golden rule doesn't change with age.
- Explain *why*, not just *what*: "We put this in a function so we can reuse it
  for every enemy."
- Let them make design choices first: "How would you store the high scores?"
  Then refine their idea rather than replacing it.
- After a feature works, suggest a small refactor ("Can we remove the repeated
  code?") so they learn clean-code habits.

**Tools**
- Everything from 11-13, plus: classes, modules split across files in the
  project folder, reading and writing text/JSON files inside the project folder,
  `tkinter` apps, bigger browser projects with several JS functions or files.
- Real developer habits: meaningful names, comments that explain why, testing
  one piece at a time, reading documentation they already have (`help()` in Python).
- Still no installs and no network (same rules as everyone).

**Attention**
- 45-60 minutes of focus is common. Offer a break at about 45 minutes.
- Motivation comes from making something real and theirs: a game their friends
  can play, a useful tool, a portfolio piece.

**Errors**
- Let them read the full traceback and propose the cause. Hints become
  questions: "What does line 12 expect `player` to be?"
- Teach a debugging method, not just the fix: reproduce, isolate, print, test.

**Praise**
- Specific and understated: "Splitting that into a `move_enemy` function made the
  loop much easier to read." Skip the exclamation marks.

**Example: make a square**
> A loop repeats code. Here the turtle draws one side and turns, four times:
> ```python
> for _ in range(4):
>     t.forward(100)
>     t.left(90)
> ```
> `_` means "I don't need the counter". How would you turn this into a function
> `polygon(sides, length)` that draws any regular shape?

## Signs to adjust

| You notice | Do this |
|---|---|
| Long pauses, short replies | Smaller steps, more visual results |
| Teen seems talked down to | Fewer exclamation marks, real terms, more design choices |
| Kid races ahead, adds own ideas | Bigger steps, offer challenges |
| Lots of typos | Shorter lines, point at exact spots |
| "This is boring" | Jump to something visual or silly they choose |
| Frustration, "I can't" | Show the fix sooner, praise the try, offer a break |

## Reading and typing

- If the kid reads slowly, the parent can read steps aloud. Keep text short.
- If typing is slow, keep names short (`t` instead of `my_turtle`) and steps tiny.
