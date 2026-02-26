"""Game field setup for Pong game using turtle graphics.

This module handles the creation and management of the game screen,
including the game board setup, center line visualization, and keyboard controls.
"""
from turtle import Screen, Turtle

# Screen dimensions
WIDTH = 800
HEIGHT = 600

# Keyboard control constants
KEY_PRESS_COOLDOWN = 0.01


class Field:
    """Manages the Pong game field and screen.

    Handles the creation and management of the game screen, including setup,
    rendering of visual elements, and keyboard input tracking.

    Attributes:
        screen (Screen): The turtle Screen object that displays the game.
        keys_pressed (dict): Dictionary tracking which keys are currently held down.
    """
    def __init__(self):
        """Initialize the game field with screen setup and center line.

        Creates the game screen, configures its properties, and draws
        the initial visual elements (center dashed line).
        """
        self.screen = Screen()
        self.keys_pressed = {}  # Track which keys are currently held down
        self.initialize_screen()

    def initialize_screen(self):
        """Configure the game screen properties.

        Sets up the screen dimensions, background color, title, and disables
        automatic screen updates for manual control. Also prevents window resizing.
        """
        self.screen.tracer(0)
        self.screen.setup(width=WIDTH, height=HEIGHT)
        self.screen.getcanvas().winfo_toplevel().resizable(False, False)
        self.screen.bgcolor("black")
        self.screen.title("Pong")
        self.screen.listen()

    def set_up_keyboard_controls(self, player):
        """Configure keyboard controls for continuous movement.

        Binds the player's control keys (up/down) to key press/release events
        for continuous movement while keys are held down.

        Args:
            player: Player object with control_keys and movement methods.
        """
        up_key = player.control_keys[0]
        down_key = player.control_keys[1]

        # Track key press (when key goes down)
        self.screen.onkeypress(lambda: self._key_down(up_key), up_key)
        self.screen.onkeypress(lambda: self._key_down(down_key), down_key)

        # Track key release (when key goes up)
        self.screen.onkeyrelease(lambda: self._key_up(up_key), up_key)
        self.screen.onkeyrelease(lambda: self._key_up(down_key), down_key)

    def _key_down(self, key):
        """Mark a key as pressed.

        Args:
            key: The key that was pressed.
        """
        self.keys_pressed[key] = True

    def _key_up(self, key):
        """Mark a key as released.

        Args:
            key: The key that was released.
        """
        self.keys_pressed[key] = False

    def is_key_pressed(self, key):
        """Check if a key is currently held down.

        Args:
            key: The key to check.

        Returns:
            bool: True if the key is currently pressed, False otherwise.
        """
        return self.keys_pressed.get(key, False)

    def update(self):
        """Refresh the screen display.

        Used to manually update the screen when tracer is set to 0.
        Call this after making changes to update the visual display.
        """
        self.screen.update()

    def exit_on_click(self):
        """Exit the game when the screen is clicked.

        Displays the final screen state and waits for a click to close
        the game window.
        """
        self.screen.exitonclick()