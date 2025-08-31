from asciimatics.screen import Screen

def simple_menu(screen, options, highlight_color=Screen.COLOUR_YELLOW):
    """
    Display a simple menu using asciimatics.
    Args:
        screen: asciimatics Screen object
        options: list of option strings
        highlight_color: color for the selected option (default: yellow)
    Returns:
        The index of the selected option, or None if exited.
    """
    selected = 0
    while True:
        screen.clear()
        for i, option in enumerate(options):
            if i == selected:
                screen.print_at(f"> {option}", 2, 2 + i, colour=highlight_color)
            else:
                screen.print_at(f"  {option}", 2, 2 + i)
        event = screen.get_key()
        if event == Screen.KEY_UP:
            selected = (selected - 1) % len(options)
        elif event == Screen.KEY_DOWN:
            selected = (selected + 1) % len(options)
        elif event in (ord('\n'), 10, 13):
            return selected
        screen.refresh()
