# Input Handling Module

This module provides input handling for the Snake game.

## Functions

### get_direction_key(stdscr, current_direction)
- Returns 'UP', 'DOWN', 'LEFT', 'RIGHT' or None
- Supports arrow keys and WASD
- Prevents 180-degree turns by checking against current_direction

### get_game_action(stdscr)
- Returns 'PAUSE', 'RESTART', 'QUIT' or None
- ESC for pause, R for restart, Q for quit

## Implementation Details

- Uses curses for cross-platform terminal input
- `nodelay(True)` for non-blocking input
- Direction buffer prevents immediate 180-degree turns
- Both lowercase and uppercase keys supported
