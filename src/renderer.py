import curses


class Renderer:
    def __init__(self):
        self.stdscr = curses.initscr()
        curses.noecho()
        curses.cbreak()
        curses.curs_set(0)
        self.stdscr.keypad(True)

    def draw_board(self, snake, food, score, width, height):
        self.stdscr.clear()
        
        for r in range(height):
            for c in range(width):
                if (r, c) == food:
                    self.stdscr.addch(r, c, 'F')
                elif (r, c) in snake:
                    self.stdscr.addch(r, c, 'O')
                else:
                    self.stdscr.addch(r, c, '.')
        
        self.stdscr.addstr(height, 0, f'Score: {score}')
        self.stdscr.refresh()

    def draw_game_over(self, score):
        self.stdscr.clear()
        height, width = self.stdscr.getmaxyx()
        
        game_over_text = 'GAME OVER'
        final_score_text = f'Final Score: {score}'
        
        self.stdscr.addstr(height // 2 - 1, (width - len(game_over_text)) // 2, game_over_text)
        self.stdscr.addstr(height // 2, (width - len(final_score_text)) // 2, final_score_text)
        self.stdscr.refresh()
        
        self.stdscr.getch()

    def cleanup(self):
        curses.nocbreak()
        curses.echo()
        curses.curs_set(1)
        self.stdscr.keypad(False)
        curses.endwin()
