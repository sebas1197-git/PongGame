"""Scoreboard display for Pong game.

This module defines the Scoreboard class which manages and displays
the game score for both players.
"""
from turtle import Turtle

# Scoreboard display constants
SCORE_POSITION_LEFT_X = -100
SCORE_POSITION_RIGHT_X = 100
SCORE_POSITION_Y = 200
FONT_NAME = "Courier"
FONT_SIZE = 65
FONT_STYLE = "normal"


class Scoreboard(Turtle):
    """Manages and displays the game score.

    Inherits from turtle.Turtle to use turtle graphics for rendering text.
    Tracks scores for both players (left and right) and updates the display.

    Attributes:
        l_score (int): Left player's current score.
        r_score (int): Right player's current score.
    """

    def __init__(self):
        """Initialize the scoreboard with scores at 0."""
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.update_score_board()

    def update_score_board(self):
        """Clear and redraw the scoreboard with current scores.

        Displays left player's score on the left side and right player's
        score on the right side of the screen.
        """
        self.clear()
        self._draw_score(SCORE_POSITION_LEFT_X, self.l_score)
        self._draw_score(SCORE_POSITION_RIGHT_X, self.r_score)

    def _draw_score(self, x_position, score):
        """Draw a score at the specified position.

        Args:
            x_position (int): X coordinate for score display.
            score (int): Score value to display.
        """
        self.goto(x_position, SCORE_POSITION_Y)
        self.write(score, align="center", font=(FONT_NAME, FONT_SIZE, FONT_STYLE))

    def score(self, left_player_scored, right_player_scored):
        """Update scores when a point is scored.

        Args:
            left_player_scored (bool): True if left player scored.
            right_player_scored (bool): True if right player scored.
        """
        if left_player_scored:
            self.l_score += 1
        if right_player_scored:
            self.r_score += 1

        self.update_score_board()

