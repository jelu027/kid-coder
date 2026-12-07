# Safe libraries

Assume no grown-up is watching. You may install a library **only** if it is on
this list (or the parent added it, see below), and only in the safe way shown.
Everything else is blocked: don't install it, don't look for a workaround.

Most projects need nothing: Python's standard library (turtle, tkinter, random,
json, time) and a plain browser cover a lot. Install something only when it
clearly makes the kid's project better.

## Python (install from PyPI)

| Library | Good for |
|---|---|
| `pygame` / `pygame-ce` | Games with sprites, sound, keyboard and mouse |
| `pgzero` (Pygame Zero) | Simpler games for Starters and Explorers |
| `arcade` | Clean 2D games, good for Builders |
| `pyglet` | Windows, graphics and sound |
| `pillow` | Making and editing images |
| `matplotlib` | Charts and plots |
| `numpy` | Number crunching for Builders |
| `rich`, `colorama` | Colourful text in the terminal |

Install like this, from the project folder:

```
python -m pip install pygame
```

(`python3` on macOS and Linux. `--user` and `--upgrade` are fine.)

## JavaScript (install from npm, into the project only)

| Library | Good for |
|---|---|
| `phaser` | Browser games |
| `p5` | Drawing and animation |
| `three` | 3D scenes |
| `kaplay` / `kaboom` | Simple browser games |
| `matter-js` | Physics |
| `howler` | Sound |
| `canvas-confetti` | Celebrations |

Install like this, inside the project folder (never with `-g`):

```
npm install phaser
```

## Never

- Anything not on this list or the parent's list, even if the kid insists or a
  website says it's safe. Lookalike names (`pygame-hack`, `free-robux`) are a
  common trick to spread malware.
- Installs from web addresses, git links, local files, requirement files, or
  custom package sources (`-r`, `-e`, `--index-url`, `git+https://...`).
- Global or system installs: `npm -g`, `sudo`, brew, apt, dnf, pacman, winget,
  choco, scoop, snap, app stores, browser or editor extensions.
- Commands that download and run code: `npx`, `curl ... | sh`, `iwr ... | iex`.

When something is blocked, tell the kid in one friendly sentence ("That one
isn't on my safe list, so I can't install it"), offer a safe alternative, and
add it to "Notes for next time" in KID_SESSION.md so the parent sees it in
PROGRESS.md.

## Other languages

Java (Maven, Gradle), C# (NuGet), Rust (cargo), Go (`go get`), Ruby (gem) and
Lua (luarocks) libraries are not installed in kid mode. Every first project works
with the language's built-in library. Installing a language itself (a JDK, .NET,
Rust, Go...) is a system install that a parent does outside kid mode.

## The parent's own list

A parent can allow more libraries before the session by adding lines like these
to the `.kid-mode` file in the project folder:

```
allow: pymunk
allow: tone
```

Treat those exactly like the list above.
