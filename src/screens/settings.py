import time
from typing import Callable
from src.terminal.display import clear, push_down
from src.dispatch import dispatch
from src.data.loader import get_texts, load_language


def show_language_screen(on_finish: Callable) -> None:
    clear()
    texts = get_texts()
    language_options = texts["screens"]["language"]
    name = texts["common"]

    time.sleep(0.15)
    print(name["game_name"].center(45))
    push_down(6)

    print(language_options["option_1"].center(40))
    push_down(2)
    time.sleep(0.15)
    print(language_options["option_2"].center(50))
    push_down(10)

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
