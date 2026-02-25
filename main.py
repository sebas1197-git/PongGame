from player import Player
from field import Field
import time

#Initialize the game screen
screen = Field()
r_paddle = Player((350, 0), ("Up", "Down"))
l_paddle = Player((-350, 0), ("w", "s"))


#List event keys for player 1
screen.set_up_keyboard_controls(r_paddle)
screen.set_up_keyboard_controls(l_paddle)

game_is_on = True
while game_is_on:
    screen.update()


#Exit on click
screen.exit_on_click()
