# Age guide

Ages are rough. Watch the kid, not the number. Reading level and typing speed
matter more than age. If unsure, start with the younger style and move up.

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

## Signs to adjust

| You notice | Do this |
|---|---|
| Long pauses, short replies | Smaller steps, more visual results |
| Kid races ahead, adds own ideas | Bigger steps, offer challenges |
| Lots of typos | Shorter lines, point at exact spots |
| "This is boring" | Jump to something visual or silly they choose |
| Frustration, "I can't" | Show the fix sooner, praise the try, offer a break |

## Reading and typing

- If the kid reads slowly, the parent can read steps aloud. Keep text short.
- If typing is slow, keep names short (`t` instead of `my_turtle`) and steps tiny.
