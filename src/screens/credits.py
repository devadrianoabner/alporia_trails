from src.terminal.display import clear, push_down
from src.data.loader import get_texts
from src.dispatch import dispatch
from typing import Callable
import time


def show_credit_screen(on_finish: Callable) -> None:
    clear()
    texts = get_texts()
    credits_texts = texts["screens"]["credits"]
    name = texts["common"]

    time.sleep(0.15)
    print(name["game_name"].center(45))
    push_down(6)

    print(credits_texts["option_1"].center(40))
    push_down(2)
    time.sleep(0.15)
    print(credits_texts["option_2"].center(50))
    push_down(10)

    actions = {'\x1b': on_finish}

    dispatch(actions)
