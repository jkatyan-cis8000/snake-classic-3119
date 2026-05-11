"""Snake game core logic module."""
import random


class Snake:
    """Snake entity that tracks body positions and handles movement."""

    def __init__(self, start_row: int, start_col: int, length: int = 3):
        """Initialize snake at given position with specified length.

        Args:
            start_row: Starting row position
            start_col: Starting column position
            length: Initial length of the snake (default 3)
        """
        self.body = [(start_row, start_col - i) for i in range(length)]
        self.direction = (0, 1)  # Start moving right
        self.grow_pending = False

    def get_head(self) -> tuple[int, int]:
        """Return the head position of the snake."""
        return self.body[0]

    def set_direction(self, direction: tuple[int, int]) -> bool:
        """Set snake direction, preventing 180-degree turns.

        Args:
            direction: New direction as (row_delta, col_delta)

        Returns:
            True if direction changed, False if blocked (opposite direction)
        """
        current_row, current_col = self.direction
        new_row, new_col = direction
        # Prevent 180-degree turns
        if (new_row, new_col) == (-current_row, -current_col):
            return False
        self.direction = direction
        return True

    def move(self) -> bool:
        """Move snake one step in current direction.

        Returns:
            True if move successful, False if self-collision
        """
        head_row, head_col = self.body[0]
        row_delta, col_delta = self.direction
        new_head = (head_row + row_delta, head_col + col_delta)

        # Check self-collision (ignore tail since it will move)
        if new_head in self.body[:-1]:
            return False

        self.body.insert(0, new_head)
        if not self.grow_pending:
            self.body.pop()
        else:
            self.grow_pending = False
        return True

    def grow(self) -> None:
        """Mark snake to grow on next move."""
        self.grow_pending = True


class FoodSpawner:
    """Generates food at random positions not on snake body."""

    def __init__(self, width: int, height: int):
        """Initialize food spawner with board dimensions.

        Args:
            width: Board width
            height: Board height
        """
        self.width = width
        self.height = height

    def spawn(self, snake_body: list[tuple[int, int]]) -> tuple[int, int]:
        """Generate food position not occupied by snake.

        Args:
            snake_body: List of snake body positions

        Returns:
            (row, col) position for food
        """
        snake_set = set(snake_body)
        while True:
            row = random.randint(0, self.height - 1)
            col = random.randint(0, self.width - 1)
            if (row, col) not in snake_set:
                return (row, col)


class Game:
    """Main game state, update loop, collision detection, score tracking."""

    def __init__(self, width: int, height: int, speed: int):
        """Initialize game with board dimensions and speed.

        Args:
            width: Board width in cells
            height: Board height in cells
            speed: Game speed in milliseconds per tick
        """
        self.width = width
        self.height = height
        self.speed = speed
        self.snake = Snake(height // 2, width // 2, length=3)
        self.food_spawner = FoodSpawner(width, height)
        self.food = self.food_spawner.spawn(self.snake.body)
        self.score = 0
        self.paused = False
        self.game_over = False

    def update(self) -> None:
        """Update game state: move snake, check collisions, handle food."""
        if self.paused or self.game_over:
            return

        if not self.snake.move():
            self.game_over = True
            return

        head = self.snake.get_head()

        # Check wall collision
        if head[0] < 0 or head[0] >= self.height or head[1] < 0 or head[1] >= self.width:
            self.game_over = True
            return

        # Check food collision
        if head == self.food:
            self.snake.grow()
            self.score += 1
            self.food = self.food_spawner.spawn(self.snake.body)

    def get_state(self) -> dict:
        """Get current game state.

        Returns:
            Dictionary with snake, food, score, direction, paused, game_over
        """
        return {
            'snake': self.snake.body,
            'food': self.food,
            'score': self.score,
            'direction': self.snake.direction,
            'paused': self.paused,
            'game_over': self.game_over
        }

    def is_game_over(self) -> bool:
        """Check if game has ended.

        Returns:
            True if game over, False otherwise
        """
        return self.game_over

    def handle_input(self, direction: tuple[int, int]) -> None:
        """Handle input to change snake direction.

        Args:
            direction: New direction as (row_delta, col_delta)
        """
        self.snake.set_direction(direction)

    def reset(self) -> None:
        """Reset game to initial state."""
        self.snake = Snake(self.height // 2, self.width // 2, length=3)
        self.food = self.food_spawner.spawn(self.snake.body)
        self.score = 0
        self.paused = False
        self.game_over = False
