from src.terminal.display import clear, push_down
from src.data.loader import load_language
from src.data.loader import initial
from src.dispatch import dispatch
from src.screens.menu import show_menu_screen
from typing import Callable
import time

with open("src/img/titulo_unicode.txt", "r", encoding="utf-8") as f:
    titulo_art = f.read()


def show_title_screen() -> None:
    clear()
    print(titulo_art)
    time.sleep(0.25)


def show_trasition_screen(on_finish: Callable) -> None:
    clear()
    language_options = initial["language"]
    name = initial["initial_screen"]
    push_down(2)
    print(name["title"].center(45))
    push_down(6)
    print(language_options["option_1"].center(40))
    push_down(2)
    time.sleep(0.15)
    print(language_options["option_2"].center(50))
    push_down(10)
    print(name["sub_title"].center(57))
    print(name["login_42"].center(57))
    push_down(2)
    time.sleep(0.15)
    print(language_options["option_3"].center(45))

    def select_pt_br():
        load_language("pt_br")
        on_finish()

    def select_en():
        load_language("en")
        on_finish()

    actions = {
        '1': select_pt_br,
        '2': select_en,
        '\x1b': on_finish,
    }
    dispatch(actions)


def initializing_game() -> None:
    clear()
    time.sleep(0.30)
    show_title_screen()
    time.sleep(2.5)
    show_trasition_screen(show_menu_screen)
