#!/usr/bin/env python3
from src.terminal.input import block_signals
from src.screens.intro import initializing_game
from src.screens.menu import show_menu_screen


def main() -> None:
    with block_signals():
        initializing_game()
        while True:
            show_menu_screen()


if __name__ == "__main__":
    main()
