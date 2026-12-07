# Coding session report

**Coder:** Pip  
**Date:** Saturday afternoon  
**Time spent:** about 35 minutes  
**Project:** Turtle Builder (`builder.py`)

## What we built

A Minecraft-style builder. A turtle appears in a window, moves around with the
arrow keys, and drops a green square "block" when you press space. Pip chose
the idea (Minecraft → building) and the colours.

## New ideas learned

- **Commands with brackets:** `t.forward(20)` means "walk forward 20 steps".
- **Variables:** `t` is a named box holding the turtle.
- **Functions:** `def up():` teaches the computer a new trick called `up`.
- **Events:** `screen.onkey(up, "Up")` means "when the Up arrow is pressed, do the up trick".
- **Lists:** `colours = ["green", "brown"]`, a row of things in one box.

## Done alone vs with hints

| What | How |
|---|---|
| Typed and ran all 34 lines | alone |
| Wrote the `down`, `left`, `right` functions by copying the pattern of `up` | alone |
| Fixed a `NameError` (missing quotes around "Up") | after 2 hints |
| Window closing straight away (needed `turtle.done()`) | shown the fix, typed it herself |
| Making the block a filled square | after 1 hint |

## A moment to celebrate

When the arrow keys didn't work, Pip read the error, followed two hints, and
spotted the missing quotes herself. She also worked out on her own that `left`
should be a copy of `right` with one word changed.

## Blocked or skipped

Pip asked to install "minecraft-mod-maker" from a video she'd seen. It isn't on
kid-coder's safe list, so it wasn't installed; we built the turtle builder instead.

## Ideas for next time

- Number keys 1-4 to switch block colours (the list is already there).
- A "C" key to clear the screen and start a new build.
- A blue sky background with `turtle.bgcolor("skyblue")`.

## How to run it again

Open a terminal in the project folder and type `python builder.py`
(on Mac: `python3 builder.py`). Click the turtle window, then use the arrow keys
and space.
