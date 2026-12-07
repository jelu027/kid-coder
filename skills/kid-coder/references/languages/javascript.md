# JavaScript

**Good for:** web pages that react, browser games, things friends can open.
**Easiest level:** Starter in the browser, Explorer with Node.

## Two ways to run it

**In a browser (nothing to install):** JavaScript goes inside an HTML file.

```html
<h1 id="title">My page</h1>
<button onclick="hello()">Press me</button>
<script>
  function hello() {
    document.getElementById("title").textContent = "Hello!";
  }
</script>
```

Open `index.html` in a browser (kid layout: Ctrl+Shift+B). Refresh after each
change. Errors show in the browser console (F12, then Console).

**With Node (in the terminal):** `node --version` to check; nodejs.org to
install (parent). Run with `node main.js`. Good for quizzes and tools without a page.

## Basics

```javascript
console.log("Hello!");               // show text (Node / console)
let score = 0;                       // a variable
if (score > 10) {
  console.log("Great!");
} else {
  console.log("Keep going!");
}
for (let i = 0; i < 3; i++) {        // repeat 3 times
  console.log("Hooray!");
}
function greet(who) {                // a function
  return "Hi " + who;
}
```

Blocks use `{ }`. Lines usually end with `;`. Asking for input: in the browser
use `prompt("Your name?")` or a text box; in Node use `readline` (Explorers).

## Beginner errors in plain words

| Console says | Plain words |
|---|---|
| `ReferenceError: x is not defined` | That name doesn't exist yet: typo or capital letter. |
| `SyntaxError: Unexpected token` | A bracket, comma or quote is in the wrong place or missing. |
| `TypeError: Cannot read properties of null` | Looked for something on the page that isn't there: check the `id`. |
| Nothing happens, no error | Did you save and refresh? Is the `<script>` at the bottom? |
| `"5" + 5` gives `"55"` | Text plus a number joins them. Use `Number(x)`. |

## Good first projects

A page about a hobby, a clicker, a quiz with buttons, a dice roller, a drawing
canvas, a to-do list page.

## Libraries

Popular npm packages (`npm install ...` in the project): phaser, p5, three,
kaplay, matter-js, howler, canvas-confetti. Kid pages shouldn't load scripts from
the internet.
