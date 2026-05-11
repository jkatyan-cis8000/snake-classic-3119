"""Snake game input handling module."""
import curses


OPPOSITE_DIRECTIONS = {
    (0, 1): (0, -1),   # Right -> Left
    (0, -1): (0, 1),   # Left -> Right
    (1, 0): (-1, 0),   # Down -> Up
    (-1, 0): (1, 0),   # Up -> Down
}


def get_direction_key() -> tuple[int, int] | None:
    """Get direction from arrow keys or WASD.

    Returns:
        Direction as (row_delta, col_delta) tuple, or None if no valid key pressed.
        Supports arrow keys and WASD (case-insensitive).
    """
    try:
        key = curses.getkey()
    except curses.error:
        return None

    # Arrow keys
    if key == 'KEY_UP':
        return (-1, 0)
    elif key == 'KEY_DOWN':
        return (1, 0)
    elif key == 'KEY_LEFT':
        return (0, -1)
    elif key == 'KEY_RIGHT':
        return (0, 1)

    # WASD (case-insensitive)
    if key.upper() == 'W':
        return (-1, 0)
    elif key.upper() == 'S':
        return (1, 0)
    elif key.upper() == 'A':
        return (0, -1)
    elif key.upper() == 'D':
        return (0, 1)

    return None


def get_game_action() -> str | None:
    """Get game action from special keys.

    Returns:
        Action string ('PAUSE', 'RESTART', 'QUIT'), or None if no action key pressed.
        ESC pauses, R restarts, Q quits.
    """
    try:
        key = curses.getkey()
    except curses.error:
        return None

    if key == '\x1b':  # ESC key
        return 'PAUSE'
    elif key.upper() == 'R':
        return 'RESTART'
    elif key.upper() == 'Q':
        return 'QUIT'

    return None


def handle_input_buffer(
    current_direction: tuple[int, int],
    new_direction: tuple[int, int]
) -> tuple[int, int]:
    """Handle input buffering to prevent 180-degree turns.

    Args:
        current_direction: Current snake direction as (row_delta, col_delta)
        new_direction: Requested new direction

    Returns:
        New direction if valid, otherwise current direction
    """
    opposite = OPPOSITE_DIRECTIONS.get(current_direction)
    if opposite and new_direction == opposite:
        return current_direction
    return new_direction
