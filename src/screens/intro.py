from src.terminal.input import press_valid
from src.terminal.display import clear, push_down
from src.data.loader import initial
import time

with open("src/img/titulo_unicode.txt", "r", encoding="utf-8") as f:
    titulo_art = f.read()


def show_title_screen() -> None:
    clear()
    print(titulo_art)
    time.sleep(0.25)


def show_trasition_screen() -> None:
    clear()
    language_options = initial["language"]
    name = initial["initial_screen"]
    push_down(2)
    print(name["title"].center(45))
    push_down(1)
    print(name["sub_title"].center(5))
    print(name["login_42"].center(5))
    push_down(6)
    print(language_options["option_1"].center(40))
    push_down(2)
    time.sleep(0.15)
    print(language_options["option_2"].center(50))
    push_down(15)
    time.sleep(0.15)
    print(language_options["option_3"])


def initializing_game() -> None:
    clear()
    time.sleep(0.30)
    show_title_screen()
    time.sleep(2.5)
    show_trasition_screen()
    press_valid(['\r', '\n'])
