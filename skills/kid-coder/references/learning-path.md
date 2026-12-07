# Learning path

For kids who want to **learn to code** rather than build one particular thing
("teach me Java", "I want to get better at coding"). It works in any language:
teach each stop in the kid's language, using its card in
[languages/](languages/README.md) for the syntax. Each stop is a short,
coached lesson: explain the idea, the kid types a tiny example, then a small
challenge they solve on their own. Use
[how-to-explain-any-concept.md](concepts/how-to-explain-any-concept.md) for every stop.

Terminal programs are the default here because they work in every language.
With no language preference, use Python (or JavaScript for kids who prefer the web).
In languages with "ceremony" lines (Java, C++, C#, Go, Rust), start from the
starter file and explain those lines later.

## How to run a lesson

1. **Recap** the last stop in one sentence (from KID_SESSION.md).
2. **Explain** the new idea with an analogy and a 1-3 line example the kid types.
3. **Play**: one small change ("make it say your name three times").
4. **Challenge**: a task with no code given. Hints only if asked or stuck.
5. **Record** the stop in "Concepts covered" (alone / with hints).

Stops take about 10-15 minutes. Two or three stops make a session. Every few
stops, suggest a **mini project** that mixes what they've learned, so it doesn't
feel like school.

## Stops

| # | Stop | Concept guide | Challenge idea |
|---|---|---|---|
| 1 | Print and run | [1-foundations.md](concepts/1-foundations.md) | Print a 3-line poem |
| 2 | Variables | [1-foundations.md](concepts/1-foundations.md) | Store your favourite food and print a sentence with it |
| 3 | Input | [1-foundations.md](concepts/1-foundations.md) | Ask for a name and a colour, then greet them |
| 4 | Text and numbers | [strings.md](concepts/strings.md) | Ask for two numbers and print their sum |
| 5 | If / else | [2-making-decisions.md](concepts/2-making-decisions.md) | "Is it hot?" Ask the temperature, give advice |
| 6 | Loops | [3-repeating.md](concepts/3-repeating.md) | Print the 7 times table |
| 7 | Random | [randomness.md](concepts/randomness.md) | A dice roller |
| **Mini project** | | | **Number-guessing game or a times-table quiz** |
| 8 | Lists | [lists-and-dictionaries.md](concepts/lists-and-dictionaries.md) | A shopping list you can add to |
| 9 | Functions | [functions.md](concepts/functions.md) | A `greet(name)` function, then `area(w, h)` that returns a number |
| 10 | While loops | [3-repeating.md](concepts/3-repeating.md) | Keep asking until the password is right |
| 11 | Debugging | [debugging.md](concepts/debugging.md) | Fix a program with three planted bugs (write it for them, it's the exercise) |
| **Mini project** | | | **A quiz app with a score, or a to-do list** |
| 12 | Dictionaries | [lists-and-dictionaries.md](concepts/lists-and-dictionaries.md) | A mini phone book of pets and sounds |
| 13 | Events and windows | [events.md](concepts/events.md) | A button that counts clicks (a web page, or a window in their language) |
| 14 | Files | [files.md](concepts/files.md) | Save and load a high score |
| 15 | Classes | [classes.md](concepts/classes.md) | A `Pet` class (or struct) with `feed` and `play` |
| 16 | Algorithms | [algorithms.md](concepts/algorithms.md) | Find the biggest number in a list without a built-in max |
| **Mini project** | | | **Anything they choose, planned with the kid-project-planner** |

## By level

- **Starter:** stops 1-7, slowly, with lots of play. One stop per session is fine.
- **Explorer:** start at stop 1 for a quick check, skip what they know, aim for stops 4-12.
- **Builder:** quick check of 1-10 through a challenge each, then 11-16 and real projects.

## The planted-bugs exercise (stop 11)

This is the one time you write code for the kid: a short program (5-10 lines)
with three deliberate, kid-friendly bugs (a typo, a missing colon, a wrong
variable name). Tell them it has bugs, and coach them through finding each
one with the error-puzzle routine.
