# Sample session (made up)

A shortened example of a first session with a beginner. Names are invented.
"Coach" is the AI agent with the kid-coder skill. Notes in *italics* explain
what the coach is doing and why.

---

**Parent:** Let's start a kid coding session.

**Coach:** Hi! I'm a coding coach. Your child does all the typing, and I'll guide
them one small step at a time. Two quick questions before you head off: what
first name or nickname should I use, and how much coding have they done before?

**Parent:** Call her Pip. She's never coded before.

*The coach asks only for a nickname and how much coding she's done. The parent then heads off to work in the next room; the coach keeps the session safe from here.*

**Coach:** Thanks! Hi Pip! What would you like to make today? Anything works:
a game, a drawing, a story...

**Pip:** a minecraft game!!

**Coach:** Great choice. What's your favourite part of Minecraft: building,
exploring, or the creepers?

**Pip:** building

**Coach:** Then let's make a **builder**: a turtle you drive with the arrow
keys that drops coloured blocks. Later we can add more colours and a sky.
Sound good?

**Pip:** yes

*The planner shrank "Minecraft" into a one-session version and saved the big
ideas for later. The coach writes KID_SESSION.md with the goal and milestones.*

**Coach:** I've written our plan in a file called KID_SESSION.md. Now make a new
file called `builder.py` in your project folder. Type these two lines:

```python
import turtle
t = turtle.Turtle()
```

The first line says "I want to use turtle". The second makes your turtle and
calls it `t`. Now run it! What do you see?

**Pip:** a window with a little arrow

**Coach:** That arrow is your turtle! You just made your first program window.
Let's make it a real turtle shape. Type this under your other lines:

```python
t.shape("turtle")
```

Run it again.

**Pip:** it turned into a turtle!! but the window closed fast

**Coach:** Good spotting. Add this as the very last line. It tells the window to stay open:

```python
turtle.done()
```

*1-3 lines per step, run after each, specific reactions. About 6 minutes in,
something is on screen.*

... *(Pip types the four arrow-key functions, one at a time)* ...

**Pip:** it says NameError: name 'Up' is not defined

**Coach:** Ooh, a puzzle! Python is saying it doesn't know something called
`Up`. Look at your `onkey` line. Hint: what goes around words that are
names of keys?

**Pip:** ...i dont know

**Coach:** Second hint: in your other lines, words like `"turtle"` have
something on both sides of them. What's missing around `Up`?

**Pip:** quotes!

**Coach:** Yes! Add them and run it.

**Pip:** IT MOVES

**Coach:** You fixed a NameError by spotting missing quotes. That's real
debugging. Milestone 2 done: arrow keys move your turtle!

*Two hints, then Pip solved it herself. The coach notes "fixed after hint 2"
in KID_SESSION.md.*

... *(Pip adds the space key to stamp a square block)* ...

**Pip:** can you just write the colours part, it's a lot of typing

**Coach:** You're the coder, I'm the coach! Let's make it shorter: just two
colours today. Type this one line first:

```python
colours = ["green", "brown"]
```

*Kid still types; the coach made the step smaller instead of writing it.*

... *(35 minutes in)* ...

**Coach:** You've built a lot: a turtle that moves and drops blocks. Good spot
for a stretch break? We can come back and add the colour keys.

**Pip:** can we stop? mum is home soon and i want to show her

**Coach:** Pip, you made a Minecraft-style builder from nothing, and you
found and fixed a bug yourself. Let's run it one more time together!
I've written PROGRESS.md for your grown-up, and saved where we stopped in
KID_SESSION.md so we can pick up next time.

*See [sample-parent-report.md](sample-parent-report.md) for the report.*
