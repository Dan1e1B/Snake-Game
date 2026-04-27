# Snake Game

A simple Snake game built with Python and Pygame.

## How it works

- The game displays a grid-based board with a snake and a fruit.
- The snake moves at a constant pace and can change direction with keyboard input.
- When the snake eats a fruit, it grows longer and a new fruit is spawned.
- The game ends if the snake collides with the wall or with itself.

## Controls

- `W` or `Up Arrow` — move up
- `S` or `Down Arrow` — move down
- `A` or `Left Arrow` — move left
- `D` or `Right Arrow` — move right
- `R` — restart the game

## Requirements

- Python 3.8+
- `pygame` library

## Install dependencies

```bash
pip install pygame
```

## Run the game

From the repository folder, run:

```bash
python Game.py
```

## Notes

- The game is implemented in `Game.py`.
- The snake is controlled by the player using keyboard inputs.
- The game speed is set in `Game.FPS` inside `Game.py`.
