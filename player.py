"""Player paddle representation for Pong game.

This module defines the Player class which represents a paddle in the game,
extending the turtle Turtle class to handle paddle rendering and movement.
"""
from turtle import Turtle


class Player(Turtle):
    """Represents a player's paddle in the Pong game.

    Inherits from turtle.Turtle to leverage built-in turtle graphics
    capabilities for rendering and movement. Each player has a paddle
    that can be controlled via keyboard input.

    Attributes:
        control_keys (tuple): Keyboard keys for up and down movement.
    """

    def __init__(self, position, control_keys):
        """Initialize a player paddle at the specified position.

        Args:
            position (tuple): (x, y) coordinates where the paddle is placed.
            control_keys (tuple): Two-element tuple of keyboard keys for
                                 up and down movement (e.g., ('w', 's')).
        """
        super().__init__()
        self.control_keys = control_keys
        self.shape("square")
        self.shapesize(5, 1, 1)
        self.color("white")
        self.penup()
        self.goto(position)

    def up(self):
        """Move the paddle up by 20 pixels.

        Moves the paddle in the positive y-direction without changing
        its x-position. Called when the up control key is pressed.
        """
        self.goto(self.xcor(), self.ycor()+20)

    def down(self):
        """Move the paddle down by 20 pixels.

        Moves the paddle in the negative y-direction without changing
        its x-position. Called when the down control key is pressed.
        """
        self.goto(self.xcor(), self.ycor()-20)