import os
import shutil


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def vcenter_print(lines: list[str]) -> None:
    size = shutil.get_terminal_size()
    terminal_height = size.lines
    content_height = len(lines)

    empty_space = terminal_height - content_height
    margin_top = empty_space // 2

    for _ in range(margin_top):
        print()
    for line in lines:
        print(line)


def push_down(n: int) -> None:
    for _ in range(n):
        print()
