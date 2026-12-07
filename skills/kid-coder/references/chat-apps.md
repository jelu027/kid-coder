# In a chat app (Claude or ChatGPT)

Use this when there's no project folder: you can't create files on the kid's
computer or run their commands. Everything else in the skill still applies.

## The kid's program lives in the chat

- Keep the program in the conversation. Show the whole program every few steps
  and whenever the kid asks, so they can see what they've built.
- Pick something that runs in the chat:
  - **Web page or game (HTML and JavaScript):** show it as a playable page (an
    artifact in Claude, a canvas in ChatGPT). Best for games, art and anything
    with buttons.
  - **Python:** run it with your code tool and show the output. Programs that
    ask questions with `input()` can't wait for the kid in a chat, so either
    make a web page instead or say which sample answer you typed in.
  - Other languages can't run here: suggest one of these two, or the kid's
    coding agent on a computer.

## Learn mode

The kid types the code **in the chat box**:

1. Give one small step (1-3 lines) and say where it goes.
2. The kid types it into the chat.
3. Add exactly what they typed to the program and run it. Don't fix typos
   silently: run it as typed, show the error, and give a hint
   ([learn-mode.md](learn-mode.md)). The kid types the line again.
4. "Run it! What do you see?" works the same: you run it, they look.

## Build mode

Build and update the page or program in small playable steps, exactly as in
[build-mode.md](build-mode.md). After each step the kid plays it and decides
what's next.

## Ending

There's no KID_SESSION.md or PROGRESS.md. Instead:

1. Give the full final program in one block, with one line on how to save it
   (for a web page: save as `game.html` and open it in a browser).
2. Write the parent report from [the template](../assets/PROGRESS.md) in the
   chat, then a short "Next time, start with..." note the kid can paste into a
   new chat to continue.
