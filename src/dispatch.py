from src.terminal.input import press_valid
from typing import Callable


def dispatch(actions: dict[str, Callable]) -> None:
    key = press_valid(list(actions.keys()))
    actions[key]()
