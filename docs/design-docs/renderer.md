# Design Doc: Terminal Renderer

## Implementation Details

The `Renderer` class in `src/renderer.py` provides terminal display functionality using Python's `curses` standard library.

### Class: Renderer

#### `__init__()`
- Initializes the curses terminal interface
- Sets up terminal state: no echo, cbreak mode, hidden cursor, keypad enabled

#### `draw_board(snake, food, score, width, height)`
- Renders the game board with:
  - Snake body as 'O'
  - Food as 'F'
  - Empty cells as '.'
  - Score displayed at bottom-left

#### `draw_game_over(score)`
- Clears screen and displays:
  - "GAME OVER" centered
  - Final score centered below

#### `cleanup()`
- Restores terminal to normal state:
  - Echo enabled
  - Canonical mode restored
  - Cursor visible
  - Keypad disabled
  - Curses ended

## Assumptions

- curses is available (Linux/macOS standard library)
- Terminal supports basic character rendering
- Screen dimensions are sufficient for game board
