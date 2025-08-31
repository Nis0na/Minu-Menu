# Define animations like this
# def greet(name):
#     print(f"Hello, {name}!")

# Then call the function like this in a script where you imported animations:
# greet("Alice")

# IMPORTS

from asciimatics.screen import Screen
import time
import pyfiglet
import sys

from asciimatics.effects import Cycle, Stars
from asciimatics.renderers import FigletText
from asciimatics.scene import Scene

def demo(screen):
    effects = [
        Cycle(
            screen,
            FigletText("ASCIIMATICS", font='big'),
            int(screen.height / 2 - 8)),
        Cycle(
            screen,
            FigletText("ROCKS!", font='big'),
            int(screen.height / 2 + 3)),
        Stars(screen, 200)
    ]
    screen.play([Scene(effects, 500)])



def welcome(screen):
    screen.wait_for_input(5, "5")
    effects = [
        Cycle(
            screen,
            FigletText("Welcome to the", font='big'),
            int(screen.height / 2 - 4)
        ),
#         Cycle(
#             screen,
#             FigletText("Minu", font='big'),
#             int(screen.height / 2 - 3)
#         ),
        Cycle(
            screen,
            FigletText("Minu Menu!", font='big'),
            int(screen.height / 2 + 3)
        ),

        Stars(screen, 200)
    ]
    screen.play([Scene(effects , 200)])
    while True:
        time.sleep(5)
        screen.clear()

# Test
Screen.wrapper(welcome)
print("Welcome animation complete.")


