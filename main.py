"""Main game loop for Pong game.

This module initializes the game components and runs the main game loop,
handling user input, game updates, and rendering.
"""
from ball import Ball
from player import Player
from field import Field
from scoreboard import Scoreboard
import time

# Game speed constants
INITIAL_GAME_SPEED = 0.1
MINIMUM_GAME_SPEED = 0.04
SPEED_INCREASE_PER_COLLISION = 0.01

# Player starting positions and controls
RIGHT_PADDLE_POSITION = (350, 0)
RIGHT_PADDLE_CONTROLS = ("Up", "Down")
LEFT_PADDLE_POSITION = (-350, 0)
LEFT_PADDLE_CONTROLS = ("w", "s")


def initialize_game():
    """Initialize all game components.

    Returns:
        tuple: (screen, left_paddle, right_paddle, ball, scoreboard)
    """
    screen = Field()
    left_paddle = Player(LEFT_PADDLE_POSITION, LEFT_PADDLE_CONTROLS)
    right_paddle = Player(RIGHT_PADDLE_POSITION, RIGHT_PADDLE_CONTROLS)
    ball = Ball()
    scoreboard = Scoreboard()

    # Set up keyboard controls for both paddles
    screen.set_up_keyboard_controls(left_paddle)
    screen.set_up_keyboard_controls(right_paddle)

    return screen, left_paddle, right_paddle, ball, scoreboard


def calculate_game_speed(collision_count):
    """Calculate current game speed based on rally length.

    The game accelerates as the ball is hit more times,
    increasing difficulty as the rally continues.

    Args:
        collision_count (int): Number of paddle collisions in current rally.

    Returns:
        float: Current game speed (frame delay in seconds).
    """
    base_speed = INITIAL_GAME_SPEED - (collision_count * SPEED_INCREASE_PER_COLLISION)
    return max(MINIMUM_GAME_SPEED, base_speed)


def update_player_positions(screen, left_paddle, right_paddle):
    """Update player paddle positions based on held keys.

    Checks which keys are currently pressed and moves the paddles accordingly.

    Args:
        screen (Field): Screen object containing key state tracking.
        left_paddle (Player): Left player's paddle.
        right_paddle (Player): Right player's paddle.
    """
    if screen.is_key_pressed("w"):
        left_paddle.up()
    if screen.is_key_pressed("s"):
        left_paddle.down()
    if screen.is_key_pressed("Up"):
        right_paddle.up()
    if screen.is_key_pressed("Down"):
        right_paddle.down()


def run_game_loop(screen, left_paddle, right_paddle, ball, scoreboard):
    """Run the main game loop.

    Continuously updates game state, handles collisions, and renders the game.

    Args:
        screen (Field): The game screen.
        left_paddle (Player): Left player's paddle.
        right_paddle (Player): Right player's paddle.
        ball (Ball): The game ball.
        scoreboard (Scoreboard): The game scoreboard.
    """
    game_is_on = True
    while game_is_on:
        screen.update()
        game_speed = calculate_game_speed(ball.count_collisions)
        time.sleep(game_speed)

        # Update player positions based on input
        update_player_positions(screen, left_paddle, right_paddle)

        # Update game state
        ball.move(scoreboard)
        ball.detect_collision(right_paddle)
        ball.detect_collision(left_paddle)


def main():
    """Main entry point for the Pong game."""
    screen, left_paddle, right_paddle, ball, scoreboard = initialize_game()
    run_game_loop(screen, left_paddle, right_paddle, ball, scoreboard)
    screen.exit_on_click()


if __name__ == "__main__":
    main()
