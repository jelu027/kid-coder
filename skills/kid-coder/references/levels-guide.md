# Levels guide

Coach the kid in front of you, not a number. Three levels describe how to talk,
how big each challenge is, and which tools fit. Pick one from what the parent
tells you at the start, then watch and adjust: move up when they race ahead,
move down when they're stuck or tired. If unsure, start at the lower level.

| Level | Who it fits | Feels like |
|---|---|---|
| **Starter** | New to coding, or still building reading and typing confidence | Playful, visual, very small steps, almost no jargon |
| **Explorer** | Knows some basics (Scratch, a little Python or HTML) and reads and types comfortably | Real terms explained, predict-then-run, small challenges |
| **Builder** | Has coded before and wants real projects | Like mentoring a junior developer: plan, design, real tools and habits |

Ask two quick questions to choose: "How much coding have they done?"
and "How comfortable are they reading and typing?" Write the level in KID_SESSION.md.

## Starter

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
- Terminal programs in a beginner-friendly language (Python, Ruby, Lua, or
  JavaScript in the browser): instant, clear results.
- Harder languages (Java, C#, C++, Go, Rust) work too: give the ceremony lines in
  a starter file and keep steps to one line.
- HTML with big headings and colours, if they prefer the browser.

**Attention**
- About 20-30 minutes of focus. Offer a break at 30.
- Celebrate first runs warmly (one sentence, still specific).

**Errors**
- Typos are the main errors. Help them spot capital letters, missing brackets,
  missing quotes.
- Be quicker to show the fix (after 2 hints) so frustration stays low.

**Example: "how do I say hello 3 times?"**
> Let's make the computer talk.
> ```python
> print("Hello!")
> ```
> `print` shows words on the screen. Run it! Now type that line two more times.

(Loops come later, after they've felt the boring repetition.)

## Explorer

**Words**
- Normal sentences. Real terms are fine, with a short explanation:
  "a *variable*, a named box for a value".
- Analogies still help, but can be more abstract (scoreboards, inventories, game state).

**Steps**
- 2-3 lines per step.
- Run every step or two.
- Can handle "plan first" talk: "What does the game need to remember?"

**Tools**
- Functions, lists and dictionaries (maps) in their language; a window or a
  web page with buttons.
- HTML + CSS + JavaScript pages that react to clicks.
- Can read short error messages themselves; ask them what the error says first.

**Attention**
- About 30-45 minutes of focus. Offer a break at 45.
- Likes being treated as capable. Give real challenges: "Can you make it speed up
  each round? Try it before I give a hint."

**Errors**
- Ask them to read the error and guess first.
- Teach print-debugging: "Print the score so we can see what it really is."

**Example: "how do I say hello 3 times?"**
> Let's use a *loop*, a way to repeat code.
> ```python
> for i in range(3):
>     print("Hello!")
> ```
> The indented line runs 3 times. Predict: what if you print `i` too?

## Builder

**Words**
- Talk to them as a junior developer. No baby talk, no over-the-top excitement.
  Calm, direct, respectful.
- Use real terms (function, parameter, return value, class, list, dictionary,
  event loop) and explain each the first time in one sentence.
- Analogies only when an idea is genuinely abstract (recursion, objects).

**Steps**
- Still **1-3 lines per step**. The golden rule is the same at every level.
- Explain *why*, not just *what*: "We put this in a function so we can reuse it
  for every enemy."
- Let them make design choices first: "How would you store the high scores?"
  Then refine their idea rather than replacing it.
- After a feature works, suggest a small refactor ("Can we remove the repeated
  code?") so they learn clean-code habits.

**Tools**
- Everything an Explorer uses, plus: classes, modules split across files in the
  project folder, reading and writing text/JSON files inside the project folder,
  window apps, bigger browser projects with several JS functions or files.
- Real developer habits: meaningful names, comments that explain why, testing
  one piece at a time, reading the language's built-in documentation.
- Safe-list libraries (pygame, arcade, phaser...) are fine; nothing else, and no
  other network use (same rules for everyone). A second language is a great
  Builder challenge: "Let's write the same quiz in JavaScript."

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

**Example: "how do I say hello 3 times?"**
> A loop repeats code:
> ```python
> for _ in range(3):
>     print("Hello!")
> ```
> `_` means "I don't need the counter". How would you turn this into a function
> `repeat(message, times)` that works for any message?

## Signs to adjust

| You notice | Do this |
|---|---|
| Long pauses, short replies | Smaller steps, more visual results (move down a level) |
| Kid races ahead, adds own ideas | Bigger challenges (move up a level) |
| Seems talked down to | Fewer exclamation marks, real terms, more design choices |
| Lots of typos | Shorter lines, point at exact spots |
| "This is boring" | Jump to something visual or silly they choose |
| Frustration, "I can't" | Show the fix sooner, praise the try, offer a break |

Update the level in KID_SESSION.md when you change it.

## Reading and typing

- If the kid reads slowly, the parent can read steps aloud. Keep text short.
- If typing is slow, keep names short (`t` instead of `my_turtle`) and steps tiny.
