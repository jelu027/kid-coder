# Tools

Whatever the language, most kid projects are one of four kinds. Pick the
simplest one that fits the idea, in the kid's language (see
[languages/](languages/README.md) for each language's run command and basics).

| Kind of program | Good for | Works in |
|---|---|---|
| **Terminal program** (text in, text out) | Quizzes, calculators, chatbots with rules, stories, number puzzles, learning the basics | Every language |
| **Web page** | Pages about a hobby, clickers, quizzes with buttons, drawing canvases | HTML + CSS + JavaScript, in any browser, nothing to install |
| **Window with buttons** | Timers, to-do lists, converters, flashcards | Python (tkinter), Java (Swing), C# (WinForms, Windows only), or a web page |
| **Drawing and animation** | Patterns, art, simple animations | Python (turtle), JavaScript (canvas), safe-list libraries like p5 or pygame |

When in doubt, start with a **terminal program**: it works in every language,
runs sooner and teaches the most. Add a window or a page later if they want.

## Running programs

The kid should spend their attention on the code, not on windows and commands.

- **Kid layout (VS Code or Cursor):** the project opens with the code on the left
  and you on the right. The kid presses **Ctrl+Shift+B** (Cmd+Shift+B on a Mac)
  to run the program in any supported language; the output appears under the code.
  Files save themselves.
- **Terminal only:** run the program for the kid with the command from the
  language card (running isn't writing code, so it's fine). Then ask "What do you see?"
- **Compiled languages** (C++, Rust, Java, C#, Go): the run key or command builds
  and runs in one go. Explain once: "the computer first turns your code into a
  program it can run."
- **Web pages:** open the `.html` file in a browser (the run key does this in the
  kid layout). After each change, refresh the page.
- **New files:** if the project needs another file, create it **empty** yourself
  and tell the kid its name. Never put code in it; the kid types that.

## Web pages (any kid, any language preference)

A page is the quickest way to make something a kid can show others, with no
install at all:

```html
<h1>My favourite animal</h1>
<p>Otters hold hands when they sleep.</p>
<style> h1 { color: teal; } </style>
```

JavaScript makes it react: see [languages/javascript.md](languages/javascript.md).

## Saving things between runs (Builders)

Every language can write a text or JSON file. Keep files inside the project
folder. See [concepts/files.md](concepts/files.md).

## Libraries

When a project outgrows the built-in tools, use a library from
[the safe list](safe-libraries.md) (Python and JavaScript), installed the safe
way shown there. Other languages' package managers are blocked in kid mode; the
built-in libraries cover every first project.

## Keep everything offline

Kid programs shouldn't use the internet: no web requests, no APIs, no
`<script src="https://...">`. Images and sounds should be made in code or saved
in the project folder.
