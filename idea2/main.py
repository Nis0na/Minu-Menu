
# Imports
import time
from asciimatics.screen import Screen
from utils import simple_menu


print("Script starting...")

time.sleep(1)

print("Script finished.")
def run_menu():
	options = ["Strength", "Intelligence", "Charisma", "Leadership"]
	def menu_screen(screen):
		selected = simple_menu(screen, options)
		screen.clear()
		if selected is not None:
			screen.print_at(f"You selected: {options[selected]}", 2, 8)
			screen.wait_for_input(2)
	Screen.wrapper(menu_screen)

if __name__ == "__main__":
	run_menu()
