# Tool picker: idea → world → simplest tool

Start with tools that need **nothing installed**: Python 3 (with its standard
library) or a plain web browser. When a bigger project needs more, use a library
from kid-coder's safe list (for example pygame or Pygame Zero for games, phaser
for browser games). Never anything else.

## Step 1: pick the world

| The idea is mostly about... | World |
|---|---|
| Moving, catching, dodging, winning, scores | Games |
| Drawing, colours, patterns, things moving to look nice | Art and animation |
| Words, choices, questions, jokes, quizzes, characters talking | Stories and adventures |

If it's a mix, pick the world of the **fun core** (see scoping.md).

## Step 2: pick the simplest tool

| World | Starter | Explorer | Builder |
|---|---|---|---|
| Games | Python turtle with arrow keys, or a Python text game | Turtle with a game loop, or HTML/JS canvas | Turtle or canvas with classes, several files, a high-score file |
| Art and animation | Python turtle | Turtle, or HTML/JS canvas for animation | Generative or recursive turtle art, canvas animation, a tkinter paint app |
| Stories and adventures | Python text (`print`, `input`) | Python text with functions, or an HTML page with buttons | Text RPG with classes and save files, or a data-driven story engine |

## Tie-breakers

- **Is Python working?** If not (and the parent doesn't want to fix it now), use
  the browser: every computer has one.
- **Wants to share with family/friends?** HTML page: they can open it anywhere.
- **Slow typist?** Python turtle or text: fewer brackets and symbols than HTML/JS.
- **Has used Scratch before?** Turtle feels familiar (move, turn, repeat).
- **Wants buttons and windows?** For Explorers and Builders, tkinter or HTML.
- **Wants something useful, not a game (Builders)?** A tkinter tool: a timer, a
  flashcard app, a budget tracker that saves to a file in the project folder.

## Not in v1

| Kid asks for | Say | Offer instead |
|---|---|---|
| Minecraft mods, Roblox | "Those need extra programs installed." | Turtle builder or obby version |
| pygame, Pygame Zero, phaser | "Good choice, that one is on my safe list!" | Install it the safe way, then build |
| Unity, Godot, Unreal | "Those are big programs I can't install." | A pygame or canvas game |
| Phone app | "Phone apps need extra tools." | A browser page that works on a phone too |
| Real AI chatbot | "That needs the internet." | A scripted bot with if/else |
| Website online | "Putting it online needs a grown-up." | An HTML file that opens on this computer (noted for the parent) |

## Files to create

| Tool | File name idea |
|---|---|
| Python turtle | `game.py`, `art.py` |
| Python text | `story.py`, `quiz.py` |
| HTML/JS | `game.html`, `story.html` |

Use the kid's project name if they want: `captain_biscuit.py` (lowercase, no spaces).
