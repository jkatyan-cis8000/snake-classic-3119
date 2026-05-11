#!/usr/bin/env python3
"""Snake Game - Main Entry Point

Initializes the game, handles difficulty selection, orchestrates all components,
and runs the main game loop.
"""

import curses
import time

from src.game import Game, Snake
from src.input import get_direction_key, get_game_action
from src.renderer import Renderer
from src.difficulty import get_difficulty


def select_difficulty(stdscr):
    """Display difficulty selection menu and return selected speed."""
    renderer = Renderer()
    difficulties = [('easy', 150), ('medium', 100), ('hard', 60)]
    current = 0
    
    while True:
        stdscr.clear()
        stdscr.addstr(2, 2, "Select Difficulty")
        stdscr.addstr(4, 2, "Use arrow keys to select, Enter to confirm")
        
        for i, (name, _) in enumerate(difficulties):
            prefix = "> " if i == current else "  "
            speed = difficulties[i][1]
            stdscr.addstr(6 + i, 2, f"{prefix}{name.capitalize()} ({speed}ms)")
        
        stdscr.refresh()
        
        key = stdscr.getkey()
        if key == 'KEY_UP' and current > 0:
            current -= 1
        elif key == 'KEY_DOWN' and current < len(difficulties) - 1:
            current += 1
        elif key in ('\n', '\r', 'Enter'):
            renderer.cleanup()
            return difficulties[current][1]


def run_game(stdscr, speed):
    """Run a single game session."""
    renderer = Renderer()
    game = Game(width=40, height=20, speed=speed)
    
    try:
        while not game.is_game_over():
            if not game.paused:
                game.update()
            
            state = game.get_state()
            renderer.draw_board(
                state['snake'],
                state['food'],
                state['score'],
                game.width,
                game.height
            )
            
            key = stdscr.getkey()
            direction = get_direction_key()
            if direction:
                game.handle_input(direction)
            
            action = get_game_action()
            if action == 'PAUSE':
                game.paused = not game.paused
            elif action == 'RESTART':
                game.reset()
            elif action == 'QUIT':
                break
            
            time.sleep(speed / 1000.0)
    
    finally:
        renderer.cleanup()


def main():
    """Main entry point."""
    while True:
        try:
            speed = curses.wrapper(select_difficulty)
            curses.wrapper(lambda stdscr: run_game(stdscr, speed))
        except KeyboardInterrupt:
            break


if __name__ == '__main__':
    main()
