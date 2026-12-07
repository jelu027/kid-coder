# Sample session (made up)

A shortened first session with a beginner. Names are invented. "Coach" is the
AI agent with the kid-coder skill, open in the kid layout: Pip's code on the
left, the coach on the right. Notes in *italics* explain what the coach is
doing and why.

---

**Parent:** Let's start a kid coding session.

**Coach:** Hi! I'm a coding coach. Your child does all the typing, and I'll guide
them one small step at a time. Two quick questions before you head off: what
first name or nickname should I use, and how much coding have they done before?

**Parent:** Call her Pip. She's never coded before.

*The coach asks only for a nickname and coding experience. The parent heads off
to work in the next room; from here the coach keeps the session safe.*

**Coach:** Hi Pip! Do you want to build something, or learn step by step?

**Pip:** build something. an app that helps with my times tables

**Coach:** Great idea. What's the most important part: practising, getting a
score, or seeing which ones you got wrong?

**Pip:** getting a score!

**Coach:** Then today let's build a times-table quiz that asks questions and gives
you a score. Later we can add a timer. Sound good?

*The planner turned the idea into a one-session version with five milestones and
saved it in KID_SESSION.md. Pip is a Starter, so steps are 1-2 lines.*

**Coach:** Your file `main.py` is open on the left. Under the line that says
"Your code goes below this line!", type:

```python
answer = input("What is 7 x 8? ")
```

`input` asks a question and waits for you to type. Your answer goes into a box
called `answer`. Press **Ctrl+Shift+B** to run it. What happens?

**Pip:** it asked me!! i typed 56

**Coach:** Your program just asked its first question. Now let's check the answer.
Type these two lines:

```python
if answer == "56":
    print("Correct!")
```

The second line starts with 4 spaces. That means "only do this if the answer
is right". Run it and answer 56.

**Pip:** it says SyntaxError: unterminated string literal

*Pip typed `print("Correct!)`, with the closing quote missing.*

**Coach:** Ooh, a puzzle! Python is saying some words started with a quote mark
but never finished. Look at line 6. What do words in your program usually
have on both sides?

**Pip:** quotes... OH there's only one

**Coach:** You found it yourself. That's real debugging! Add the missing quote
and run it again.

*Pip found the bug after one hint. The coach writes "fixed after 1 hint" in
KID_SESSION.md.*

... *(Pip adds `else`, then random numbers with `import random`)* ...

**Pip:** can you just write the loop part, its a lot of typing

**Coach:** You're the coder, I'm the coach! Let's make it shorter: just one line
this time.

```python
for i in range(5):
```

Then press Tab before your other lines so they move to the right. That puts
them inside the loop.

*The kid still types; the coach made the step smaller instead of writing it.*

... *(35 minutes in, the quiz asks 5 questions and counts the score)* ...

**Coach:** You've built a real quiz: random questions, right or wrong, and a
score. Good spot for a stretch break?

**Pip:** can we stop? mum is home soon and i want to show her

**Coach:** Pip, you built a times-table quiz from nothing, and you found and fixed
a bug yourself. Let's run it one more time! I've written PROGRESS.md for your
grown-up, and saved where we stopped in KID_SESSION.md so we can pick up next time.

*See [sample-parent-report.md](sample-parent-report.md) for the report.*
