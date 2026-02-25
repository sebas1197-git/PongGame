"""Game field setup for Pong game using turtle graphics.

This module handles the creation and management of the game screen,
including the game board setup and center line visualization.
"""
from turtle import Screen, Turtle

WIDTH = 800
HEIGHT = 600


class Field:
    """Manages the Pong game field and screen.

    Handles the creation and management of the game screen, including setup,
    rendering of visual elements (center line), and game loop management.

    Attributes:
        screen (Screen): The turtle Screen object that displays the game.
        line (Turtle): Turtle object used to draw the center line.
    """
    def __init__(self):
        """Initialize the game field with screen setup and center line.

        Creates the game screen, configures its properties, and draws
        the initial visual elements (center dashed line).
        """
        self.screen = Screen()
        self.line = Turtle()
        self.initialize_screen()
        self.draw_center_line()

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


    def draw_center_line(self, dash_length=20, gap_length=20):
        """Draw a dashed center line down the middle of the field.

        Args:
            dash_length: Length of each dash segment in pixels (default: 20).
            gap_length: Length of each gap between dashes in pixels (default: 20).
        """
        self.line.hideturtle()
        self.line.color("white")
        self.line.penup()
        self.line.goto(0, HEIGHT / 2 - 10)
        self.line.setheading(270) # Face downward

        while self.line.ycor() > -HEIGHT/2 + 25:
            self.line.pendown()
            self.line.forward(dash_length)
            self.line.penup()
            self.line.forward(gap_length)

    def set_up_keyboard_controls(self, player):
        """Configure keyboard controls for a player.

        Binds the player's control keys (up/down) to their respective
        movement methods.

        Args:
            player: Player object with control_keys and movement methods.
        """
        self.screen.onkey(player.up, player.control_keys[0])
        self.screen.onkey(player.down, player.control_keys[1])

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