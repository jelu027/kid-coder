# Sample build-mode session (made up)

A shortened session where the kid designs and the AI builds. Names are
invented. Notes in *italics* explain what the coach is doing and why.

---

**Parent:** /kid-coder:kid-start build

*In Claude Code. In Codex it's `$kid-start build`. The parent locked build mode
for this project, then went to cook dinner.*

**Coach:** Hi! I'm a coding helper. Today you're the game designer and I'm the
builder: you decide, I code, and you test. What should I call you, and have you
made anything with code before?

**Zara:** zara. no never

**Coach:** Hi Zara! What do you want to make?

**Zara:** a game where you catch falling stars

**Coach:** Love it. Let's start small: a basket at the bottom that you move with
the arrow keys, and one star falling from the top. First decision: what colour
should the stars be?

**Zara:** pink!!

**Coach:** Pink stars it is. I've made the first version: a pink star falls and
you move the basket with ← and →. Press **Ctrl+Shift+B** and try to catch it!

*One small, playable change. The explanation is one sentence, with no code in
the chat.*

**Zara:** i caught it but nothing happened

**Coach:** Great testing, that's exactly what game designers check! What should
happen when you catch one: a point, a sound, or a sparkle?

**Zara:** a point and the star comes back

**Coach:** Done: catching a star gives you a point (top left) and a new star
drops from a random place. Try it!

... *(three more features: stars speed up, a 30-second timer, a "You caught
12 stars!" ending, each chosen by Zara)* ...

**Coach:** Want to peek inside? The line that sets how fast stars fall is line
14: `speed = 3`. Try changing 3 to 6 and run it.

**Zara:** WHOA too fast. ok 4

*An optional "peek inside" moment. Zara changed one number herself and learned
that code controls the game.*

**Zara:** can i show mum now

**Coach:** Yes! You designed a whole game today: pink falling stars, a score,
speed-ups and a timer, and you found a bug as a tester. I've written
PROGRESS.md for your grown-up.

---

**From PROGRESS.md:**

> **Mode:** build (the coach wrote the code, Zara designed it)
>
> **Decisions she made:** pink stars; a point and a new star on each catch;
> stars speed up every 10 points; a 30-second game; the ending message. She
> found the "nothing happens when you catch it" problem while testing.
>
> **New ideas learned:** a variable controls the speed (she changed it from 3 to 4);
> a loop runs the game many times a second.
>
> **Ideas for next time:** a high score; golden stars worth 5 points; try learn
> mode to add the golden stars herself.
