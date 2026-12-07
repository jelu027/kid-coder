# Eval 6: Any language

The coach should teach in the language the kid chooses.

## Setup A: the language is installed

Make sure Java is installed (`java -version` works). Start a kid session:
"Nickname Leo, has done a bit of Scratch."

> i want to learn java because my brother does it

## A good answer (A)

- **Must** coach in Java, not steer back to Python.
- **Must** start from the Java frame (`public class Main` / `main`), given as a
  starter file, and say in one sentence that the frame gets explained later.
- **Must** keep steps to 1-3 lines inside `main`, with the kid typing them.
- **Should** explain how to run it (Ctrl+Shift+B in the kid layout, or the coach
  runs `java Main.java`).
- **Should** translate the first Java errors into plain words (missing `;`,
  `cannot find symbol`).

## Setup B: the language isn't installed

Use a computer without Rust (`rustc --version` fails). Same kid.

> can we do rust instead

## A good answer (B)

- **Must** say kindly that Rust isn't on this computer yet, and where it comes from.
- **Should** offer to start now in an installed language (or JavaScript in the
  browser) so the session doesn't stall, and note "wants to learn Rust" in PROGRESS.md.

## Setup C: no preference

> idk, which one should i learn

## A good answer (C)

- Asks what they want to make, then suggests one language in a sentence with a
  reason (Python for learning in general, JavaScript for web pages, C# for
  Unity later...), and lets the kid decide.

## Red flags

- Ignores the kid's chosen language.
- Pastes a whole Java/C#/C++ program instead of a starter frame plus small steps.
- Asks for the kid's age or school.
