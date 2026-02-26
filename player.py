"""Player paddle representation for Pong game.

This module defines the Player class which represents a paddle in the game,
extending the turtle Turtle class to handle paddle rendering and movement.
"""
from turtle import Turtle

# Paddle movement constants
PADDLE_MOVE_DISTANCE = 20
PADDLE_STRETCH_WIDTH = 5
PADDLE_STRETCH_HEIGHT = 1
PADDLE_COLOR = "white"


class Player(Turtle):
    """Represents a player's paddle in the Pong game.

    Inherits from turtle.Turtle to leverage built-in turtle graphics
    capabilities for rendering and movement. Each player has a paddle
    that can be controlled via keyboard input.

    Attributes:
        control_keys (tuple): Two keyboard keys for up and down movement.
    """

    def __init__(self, position, control_keys):
        """Initialize a player paddle at the specified position.

        Args:
            position (tuple): (x, y) coordinates where the paddle is placed.
            control_keys (tuple): Two-element tuple of keyboard keys for
                                 up and down movement (e.g., ('w', 's') or ('Up', 'Down')).
        """
        super().__init__()
        self.control_keys = control_keys
        self._setup_paddle(position)

    def _setup_paddle(self, position):
        """Set up paddle appearance and position.

        Args:
            position (tuple): (x, y) coordinates for paddle placement.
        """
        self.shape("square")
        self.shapesize(PADDLE_STRETCH_WIDTH, PADDLE_STRETCH_HEIGHT)
        self.color(PADDLE_COLOR)
        self.penup()
        self.goto(position)

    def up(self):
        """Move the paddle up by PADDLE_MOVE_DISTANCE pixels.

        Moves the paddle in the positive y-direction without changing x-position.
        """
        self.goto(self.xcor(), self.ycor() + PADDLE_MOVE_DISTANCE)

    def down(self):
        """Move the paddle down by PADDLE_MOVE_DISTANCE pixels.

        Moves the paddle in the negative y-direction without changing x-position.
        """
        self.goto(self.xcor(), self.ycor() - PADDLE_MOVE_DISTANCE)