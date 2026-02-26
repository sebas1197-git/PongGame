"""Ball physics and collision detection for Pong game.

This module defines the Ball class, which handles ball movement, bouncing,
collision detection with paddles, and scoring mechanics.
"""
from turtle import Turtle
from field import WIDTH, HEIGHT
import random
import time

# Ball movement constants
MOVE_SPEED = 10
BOUNCE_COOLDOWN = 0.5
WALL_BOUNCE_OFFSET = 20
PADDLE_COLLISION_DISTANCE = 50
PADDLE_COLLISION_OFFSET = 20


class Ball(Turtle):
    """Represents the ball in the Pong game.

    Inherits from turtle.Turtle to handle rendering and movement.
    Manages ball physics, collisions with paddles and walls, and scoring.

    Attributes:
        direction_move_x (int): Horizontal velocity (-MOVE_SPEED or +MOVE_SPEED).
        direction_move_y (int): Vertical velocity (-MOVE_SPEED or +MOVE_SPEED).
        last_bounce_time (float): Timestamp of last paddle collision.
        count_collisions (int): Number of paddle collisions in current rally.
    """

    def __init__(self):
        """Initialize the ball at the center of the screen."""
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.goto(0, 0)
        self.direction_move_y = random.choice([-MOVE_SPEED, MOVE_SPEED])
        self.direction_move_x = random.choice([-MOVE_SPEED, MOVE_SPEED])
        self.last_bounce_time = 0
        self.count_collisions = 0

    def move(self, scoreboard):
        """Update ball position and handle scoring.

        Checks if the ball went past the paddles (left/right edges).
        If so, resets position, updates score, and resets rally counter.

        Also handles bouncing off top/bottom walls.

        Args:
            scoreboard: Scoreboard object to update scores.
        """
        # Check if ball scored (passed a paddle)
        left_scores = self.xcor() > WIDTH / 2
        right_scores = self.xcor() < -WIDTH / 2

        if left_scores or right_scores:
            self._reset_position()
            self.count_collisions = 0
            self.generate_random_direction()
            scoreboard.score(left_scores, right_scores)

        # Bounce off top/bottom walls
        if not (HEIGHT / 2 - WALL_BOUNCE_OFFSET > self.ycor() > -HEIGHT / 2 + WALL_BOUNCE_OFFSET):
            self.bounce_y()

        # Update position
        self.goto(self.xcor() + self.direction_move_x, self.ycor() + self.direction_move_y)

    def _reset_position(self):
        """Reset ball to center of screen."""
        self.goto(0, 0)

    def bounce_y(self):
        """Reverse vertical direction (bounce off horizontal walls)."""
        self.direction_move_y = -self.direction_move_y

    def bounce_x(self):
        """Reverse horizontal direction with cooldown to prevent multiple bounces.

        Uses a time-based throttle to ensure the ball only bounces once per paddle contact,
        even if the collision detection runs multiple times.
        """
        current_time = time.time()
        if current_time - self.last_bounce_time > BOUNCE_COOLDOWN:
            self.direction_move_x = -self.direction_move_x
            self.last_bounce_time = current_time

    def generate_random_direction(self):
        """Generate random direction for ball after scoring.

        Sets a random vertical direction and resets horizontal direction
        with cooldown timer ready for next paddle collision.
        """
        self.direction_move_y = random.choice([-MOVE_SPEED, MOVE_SPEED])
        self.last_bounce_time = time.time()

    def detect_collision(self, player):
        """Detect and handle collision with a player paddle.

        Checks if ball is:
        1. Beyond the paddle's x-position (approaching from correct direction)
        2. Close enough to the paddle (within collision distance)

        If both conditions are met, bounces the ball and increments collision counter.

        Args:
            player: Player object (paddle) to check collision with.
        """
        # Determine if ball is beyond paddle's x-position
        is_approaching_right_paddle = player.xcor() > 0 and self.xcor() > player.xcor() - PADDLE_COLLISION_OFFSET
        is_approaching_left_paddle = player.xcor() < 0 and self.xcor() < player.xcor() + PADDLE_COLLISION_OFFSET
        is_beyond_x_limit = is_approaching_right_paddle or is_approaching_left_paddle

        # Check if ball is close enough to paddle
        if is_beyond_x_limit and self.distance(player) < PADDLE_COLLISION_DISTANCE:
            self.count_collisions += 1
            self.bounce_x()