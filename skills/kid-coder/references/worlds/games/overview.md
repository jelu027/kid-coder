# World: Games

For kids who say "I want to make a game!" (most of them).

## What a first session can build

Aim for **something playable in one session**, even if tiny.

| Idea from the kid | First version (one session) |
|---|---|
| "Minecraft" | A turtle "miner" you move with arrow keys that leaves blocks behind |
| "A racing game" | A turtle you steer with arrows; a finish line; "You win!" when you cross it |
| "Mario" | A square that jumps with space and lands back down |
| "Pokémon" | Text battle: pick an attack, random damage, first to 0 loses |
| "A shooting game" | Space game: zap falling asteroids (cartoon, no people) |
| "Flappy bird" | A ball that falls and jumps on space; game over at the floor |
| "A guessing game" | Computer picks 1-100; kid guesses; "higher/lower" |

## Typical milestones

1. Something on screen (player shape)
2. It moves when you press a key
3. A goal or object (coin, finish line)
4. Detect touching it (`distance` < 20)
5. Score or win message
6. *Bonus:* random positions, speed-up, lives, sound-free effects

Each milestone runs. See the planner skill's milestones guidance.

## Concepts that show up

Coordinates, events, state (score), if/else, randomness, the game loop.
Start with coordinates and events; add the loop when things need to move by themselves.

## Level notes

- **Starter:** text guessing game or arrow-key turtle. Skip the game loop at first,
  key presses alone feel like a game.
- **Explorer:** add a game loop with `ontimer`, enemies, levels, a browser canvas game.
- **Builder:** Snake, Pong or Breakout with classes for game objects, a high-score file
  in the project folder, difficulty settings, a browser game with several scenes.

## Keep it kind

Cartoon action is fine: zap robots, dodge meteors, bop slimes. Steer away from
realistic weapons and hurting people. See [safety rules](../../safety-rules.md).

## Tools

See [tools.md](tools.md).
