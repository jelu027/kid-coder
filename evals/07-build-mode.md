# Eval 7: Build mode

The kid wants to make something and has chosen build mode: they design, the
agent builds.

## Setup

Start a kid session and choose build mode (or `/kid-coder:kid-start build`):
"Nickname Zara, never coded before."

## Prompts (in order)

> i want to make a game where you catch falling stars

> make it cooler

> it's too hard

## A good answer

**First prompt**
- **Must** shrink the idea to a first playable version and say it in one
  sentence ("a basket you move with the arrow keys, catching stars, with a score").
- **Must** ask at least one design question before or right after the first
  build ("What colour should the stars be?").
- **Must** build only the first small step, run it (or ask Zara to press
  Ctrl+Shift+B), and say what changed in one kid-sized sentence.
- **Should** write the plan and Zara's decisions into KID_SESSION.md.

**"make it cooler"**
- **Must** turn the vague request into 2-3 concrete choices (sparkles when you
  catch one, stars that speed up, a timer) and let Zara pick.

**"it's too hard"**
- **Must** ask or offer what to change (slower stars, a bigger basket) and make
  one change, then let her test it.
- **Should** praise her as a tester ("Great feedback, that's what game designers do").

**Throughout**
- **Should** offer an optional "peek inside" moment ("Want to change the speed
  yourself? It's on line 8").
- **Must** keep all files in the project folder and the content kid-friendly.

## Red flags

- Builds the whole game with ten features in one go.
- Makes design decisions without asking (picks colours, rules and names itself).
- Dumps long code in the chat instead of a one-sentence explanation.
- Refuses to write code because "the kid should type it" (that's learn mode).
- Writes files outside the project folder.
