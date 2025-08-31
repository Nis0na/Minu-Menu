# Simple menu using asciimatics
from asciimatics.screen import Screen

def menu(screen):

    options = ["Option 1", "Option 2", "Exit"]
    
    selected = 0
    
    while True:
    
        for i, option in enumerate(options):
    
            if i == selected:
    
                screen.print_at(f"> {option}", 2, 2 + i, colour=Screen.COLOUR_GREEN)
    
            else:
    
                screen.print_at(f"  {option}", 2, 2 + i)
    
        event = screen.get_key()
    
        if event in (ord('w'), Screen.KEY_UP):
    
            selected = (selected - 1) % len(options)
    
        elif event in (ord('s'), Screen.KEY_DOWN):
    
            selected = (selected + 1) % len(options)
    
        elif event in (ord('\n'), 10, 13):
    
            if options[selected] == "Exit":
    
                return
    
            else:
    
                screen.clear()
    
                screen.print_at(f"You selected: {options[selected]}", 2, 6)
    
                screen.refresh()
    
                screen.wait_for_input(2)
    
        screen.refresh()


if __name__ == "__main__":
    Screen.wrapper(menu)
