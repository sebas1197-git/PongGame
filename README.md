# Pong Game

A classic Pong game implementation in Python using the `turtle` graphics library. Two players compete in a fast-paced paddle game with dynamic difficulty that increases as rallies get longer.

## Features

- **Two-player gameplay** - Control both paddles with keyboard controls
- **Dynamic difficulty** - Game speed increases with each paddle collision in a rally
- **Real-time scoring** - Live score display for both players
- **Smooth continuous movement** - Hold down keys for smooth paddle control
- **Physics simulation** - Realistic ball physics with bouncing and collision detection
- **Professional codebase** - Well-documented, refactored code following best practices

## Requirements

- Python 3.7+
- `turtle` module (included with Python standard library)

## Installation

No additional packages required. Simply clone or download the project:

```bash
cd path/to/Pong
```

## How to Play

### Starting the Game

```bash
python main.py
```

### Controls

**Left Player (Left Side):**
- `W` - Move paddle up
- `S` - Move paddle down

**Right Player (Right Side):**
- `Up Arrow` - Move paddle up
- `Down Arrow` - Move paddle down

### Game Rules

1. Each player controls a paddle on opposite sides of the screen
2. The ball bounces between paddles
3. If a paddle misses the ball, the opponent scores a point
4. The ball resets to the center after each point
5. Game speed increases with each paddle collision, making rallies progressively harder
6. Click the window to exit the game

## Game Speed

The game features dynamic difficulty:
- **Initial speed:** 0.1 seconds per frame
- **Speed increase:** -0.01 seconds per paddle collision
- **Minimum speed:** 0.04 seconds per frame (maximum difficulty)

This means longer rallies get progressively faster, increasing challenge and excitement.

## Project Structure

```
Pong/
├── main.py           # Game initialization and main loop
├── field.py          # Game screen and keyboard controls
├── ball.py           # Ball physics and collision detection
├── player.py         # Paddle rendering and movement
├── scoreboard.py     # Score display and management
├── .gitignore        # Git ignore rules
└── README.md         # This file
```

## Code Architecture

### `main.py`
- Entry point for the game
- Initializes all game components
- Runs the main game loop
- Handles frame updates and timing

### `field.py`
- Manages the game screen (800x600 pixels)
- Handles keyboard input tracking for continuous movement
- Provides screen update and exit functionality

### `ball.py`
- Implements ball physics and movement
- Handles collision detection with paddles and walls
- Manages ball bouncing with collision cooldown
- Tracks collision count for difficulty scaling

### `player.py`
- Represents player paddles
- Handles paddle rendering and positioning
- Provides movement methods (up/down)

### `scoreboard.py`
- Displays game scores
- Updates scores when points are scored
- Manages visual display of both player scores

## Implementation Highlights

### Continuous Key Input
The game uses `onkeypress()` and `onkeyrelease()` events to track which keys are currently held down, enabling smooth continuous paddle movement rather than requiring repeated key presses.

### Collision Cooldown
A time-based throttle system prevents the ball from bouncing multiple times on a single paddle contact, ensuring clean physics behavior even if collision detection runs multiple times per frame.

### Dynamic Difficulty
Game speed scales with collision count during a rally. After each point, the rally counter resets, allowing players to catch their breath before the next rally.

### Clean Code
All code includes:
- Comprehensive module and class docstrings
- Named constants replacing magic numbers
- Helper methods for complex operations
- Type hints in documentation
- Consistent naming conventions

## Performance Considerations

- Frame rate adjusts dynamically based on difficulty (20-25 FPS at base speed, up to 25 FPS at max speed)
- Efficient collision detection using distance calculations
- Minimal memory footprint using turtle graphics

## Future Enhancement Ideas

- Add AI opponent for single-player mode
- Implement sound effects
- Add difficulty settings
- Implement power-ups
- Add replay functionality
- Create game statistics tracking
- Add pause/resume functionality
- Implement ball spin mechanics

## License

This project is provided as-is for educational purposes.

## Author

Sebastian Gil - Developed as a classic Pong implementation to demonstrate game development concepts in Python.
