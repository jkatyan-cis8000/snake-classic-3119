# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- `src/game.py`: Core game logic - snake state, movement, food spawning, collision detection, score tracking
- `src/input.py`: Input handling - directional controls (arrow keys/WASD), game controls (pause, restart)
- `src/renderer.py`: Terminal rendering - draws snake, food, score, game-over screen using curses or blessed
- `src/difficulty.py`: Difficulty configuration - easy/medium/hard speed settings
- `src/main.py`: Entry point - initializes game, handles main loop, orchestrates components
- `src/__init__.py`: Package initialization
- `requirements.txt`: External dependencies (curses is stdlib, optionally blessed for better terminal support)
- `tests/`: Test modules for game logic (optional - may be added later)

## Interfaces

### Core Game Module (`src/game.py`)

**Classes:**
- `Snake`: Manages snake state (body, direction, length)
  - `move(direction)` - returns new head position, updates body
  - `grow()` - increases snake length
  - `check_self_collision()` - returns bool
  - `get_head()` - returns (row, col) tuple
  - `get_body()` - returns list of (row, col) tuples

- `FoodSpawner`: Generates food positions
  - `spawn(width, height, snake_body)` - returns (row, col) not on snake

- `Game`: Main game controller
  - `__init__(width, height, speed)` - initialize board
  - `update()` - advance one frame, returns score
  - `handle_input(direction)` - process player input
  - `is_game_over()` - returns bool
  - `reset()` - restart game
  - `get_state()` - returns dict with snake, food, score

### Input Module (`src/input.py`)

**Functions:**
- `get_direction_key()` - returns 'UP', 'DOWN', 'LEFT', 'RIGHT' or None
- `get_game_action()` - returns 'PAUSE', 'RESTART', 'QUIT' or None

### Renderer Module (`src/renderer.py`)

**Classes:**
- `Renderer`: Terminal display
  - `__init__()` - initialize terminal
  - `draw_board(snake, food, score, width, height)` - render current state
  - `draw_game_over(score)` - show game over screen
  - `cleanup()` - restore terminal state

### Difficulty Module (`src/difficulty.py`)

**Functions:**
- `get_difficulty(name)` - returns speed (ms delay per frame)
  - 'easy': 150ms
  - 'medium': 100ms
  - 'hard': 60ms

## Shared Data Structures

**Position:** `(row: int, col: int)` - Grid coordinates

**Direction:** `str` - One of: 'UP', 'DOWN', 'LEFT', 'RIGHT'

**Game State:** 
```python
{
    'snake': [(r0,c0), (r1,c1), ...],  # body from head to tail
    'food': (row, col),                # current food position
    'score': int,                      # food eaten count
    'direction': 'UP|DOWN|LEFT|RIGHT',
    'game_over': bool,
    'paused': bool
}
```

## External Dependencies

- **Python standard library only**: `curses` for terminal rendering (Linux/macOS) or `blessed` for cross-platform terminal handling
- **Optional**: `blessed` if curses proves insufficient for Windows compatibility

## Game Rules Summary

1. Snake starts at center, length 3, moving right
2. Food spawns randomly (not on snake)
3. Snake moves one cell per frame
4. Eating food: grow by 1, score +1, new food spawns
5. Game over on wall collision or self collision
6. Input buffering prevents 180-degree turns in single frame
