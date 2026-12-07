# Stories and adventures: tools

Nothing to install.

| Tool | Needs | Best for |
|---|---|---|
| Python text in the terminal | Python 3 | Adventures, quizzes, Mad Libs (Starter+) |
| Python tkinter window | Python 3 | Story with buttons for choices (Explorer+) |
| HTML page with buttons | Any browser | Clickable story, shareable with family (Explorer+) |

## Run it

- Python: `python3 story.py` (macOS/Linux) or `python story.py` / `py story.py` (Windows).
  The story happens in the terminal; type answers and press Enter.
- Browser: double-click `story.html`; refresh after saving.

## Pattern: two-choice adventure (Python)

```python
print("You wake up in a castle made of cheese.")
choice = input("Go to the LEFT door or the RIGHT door? ").lower()

if choice == "left":
    print("A friendly mouse offers you a cracker. You win!")
else:
    print("You fall into a pool of fondue. Oops! The end.")
```

## Pattern: quiz with a score

```python
score = 0
answer = input("How many legs does a spider have? ")
if answer == "8":
    print("Correct!")
    score = score + 1
else:
    print("It's 8!")
print("Your score:", score)
```

## Pattern: play again (while)

```python
playing = "yes"
while playing == "yes":
    # ...the story goes here...
    playing = input("Play again? ").lower()
```

## Pattern: rooms as functions (Explorer+)

```python
def hall():
    print("You're in the great hall.")
    if input("Go to the kitchen? ").lower() == "yes":
        kitchen()

def kitchen():
    print("Something smells like pancakes...")

hall()
```

## Pattern: slow typing effect (fun, optional)

```python
import time
def say(text):
    for letter in text:
        print(letter, end="", flush=True)
        time.sleep(0.03)
    print()
```

## Pattern: browser story with buttons

```html
<!DOCTYPE html>
<html>
<body style="font-family: sans-serif; font-size: 22px">
  <p id="story">You find a glowing door.</p>
  <button onclick="openDoor()">Open it</button>
  <button onclick="walkAway()">Walk away</button>
  <script>
    function openDoor() {
      document.getElementById("story").textContent = "A puppy made of stars jumps out!";
    }
    function walkAway() {
      document.getElementById("story").textContent = "You hear a sad little 'boop'.";
    }
  </script>
</body>
</html>
```

## Starter files

`templates/starter-files/stories-and-adventures/`.

## Avoid in v1

Calling AI or chatbot APIs from the kid's program, web requests, text-to-speech
libraries, anything that needs installing.
