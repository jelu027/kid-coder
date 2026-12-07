# Debugging: being a bug detective

> Examples here are in Python, the shortest to read. Teach them in the kid's
> language: its card in [languages/](../languages/README.md) shows the same
> ideas in that syntax.

**Analogy:** A detective solving a mystery. Collect clues, make a guess, test it.
Bugs aren't failures; they're mysteries, and every programmer solves them every day.

**Level:** 1 (start in the very first session). **Worlds:** all.

For error messages, follow [error-puzzles.md](../error-puzzles.md). This file is
about the detective skills.

## Detective moves

1. **What did you expect? What happened?** Say both out loud.
2. **Read it like the computer.** Go line by line, slowly. "Line 1 makes the
   turtle. Line 2 moves it 100..."
3. **Print clues.** Show what the program really thinks:
   ```python
   print("score is", score)
   ```
   Browser: `console.log("score is", score);`
4. **Change one thing at a time,** then run.
5. **Shrink it.** Comment out lines with `#` to find which one causes the trouble.
6. **Rubber duck.** Explain the code to a toy, a pet or the parent. Often the bug
   jumps out while explaining.

## Questions to guide the kid

- "Which line do you think is in charge of that?"
- "What's in the `score` box right now? How could we find out?"
- "Did the program even reach that line? Let's print something there."
- "What did we change since it last worked?"

## Habits to praise

- Running often (so bugs are small)
- Reading the error before asking
- Making a guess, even a wrong one
- Using `print` to check

## For Starters

Keep it to: read the error together, look at the line, check spelling and
brackets. Make "spot the difference" between their line and the example.

## For Explorers and Builders

Teach the full loop: hypothesis → test → result. Let them try first; give
hints as questions.
