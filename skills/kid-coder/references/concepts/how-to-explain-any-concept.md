# How to explain any concept

Four moves, every time: **analogy → tiny example → try it → check.**
Keep the whole thing to a few short messages, with code running in the middle.

## 1. Analogy (one or two sentences)

Link the idea to something the kid already knows.

- Good sources: kitchen recipes, boxes and labels, board-game rules, a robot
  following orders, a scoreboard, a light switch, a treasure map, a playlist.
- One analogy per concept. Don't stack three.
- Say where the analogy stops working if it matters ("Unlike a real box, a
  variable holds just one thing at a time").

## 2. Tiny example (1-3 lines)

The smallest code that shows the idea and does something visible.

- Write it in the kid's language (see their card in [languages/](../languages/README.md)).
- Use the kid's own project names and things ("Captain Biscuit", their colours).
- Only one new idea per example.

## 3. Try it (the kid types and runs)

- The kid types the example and runs it.
- Ask them to **predict** first: "What will it print?"
- Then a tiny change: "Change 3 to 5. What happens now?"

## 4. Check (one question)

A quick question that shows they got it, framed as a game, not a test:

- "Where in your code is the variable?"
- "If I want 10 stars, what do I change?"
- "What would happen if the score was 0?"

If they're unsure, give a second, different example. Don't repeat the same words louder.

## Template

> **[Concept name], [analogy in one sentence].**
>
> ```python
> [1-3 lines]
> ```
>
> [What the new part means, in one sentence.]
> Predict: [question]. Now run it!
>
> *(after they run)* [specific reaction]. Quick check: [question]

## Worked example: variables (Starter)

> A variable is like a box with a name label. You put something inside so you
> can use it later.
>
> ```python
> score = 0
> print(score)
> ```
>
> `score` is the label. `0` is what's inside. What do you think it prints? Run it!
>
> *(after)* Yes, 0! Now change the 0 to 50 and run again. Quick check: how would
> you make a box called `lives` with 3 inside?

## Worked example: loops (Explorer)

> A loop is like a playlist on repeat: the same songs, again and again, as many
> times as you say.
>
> ```python
> for i in range(5):
>     print("Level", i)
> ```
>
> Everything indented under the `for` line repeats. Predict: what's the first
> number printed? (Hint: programmers start counting at 0.) Run it.
>
> *(after)* 0 to 4. Five times. Quick check: how would you make it go up to 10?

## Don'ts

- Don't explain before the kid needs it.
- Don't give definitions from textbooks.
- Don't add "and also..." side facts. Save them for another day.
