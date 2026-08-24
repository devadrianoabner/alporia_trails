from src.terminal.display import clear
from src.terminal.input import press_valid
from src.data.loader import arts
import time

with open("src/img/titulo_ascii.txt", "r", encoding="utf-8") as f:
    titulo_art = f.read()


def show_title_screen() -> None:
    clear()
    print(titulo_art)
    time.sleep(0.25)


def show_trasition_screen() -> None:
    clear()
    language_options = arts["language"]
    print("Ａｌｐｏｒｉａ  Ｔａｌｅｓ".center(90))
    print("1 － Ｐｏｒｔｕｇｕｓ ｄｏ Ｂｒａｓｉｌ".center(90))
    time.sleep(0.15)
    print("2 － Ｅｎｇｌｉｓｈ".center(90))
    time.sleep(0.15)
    print(language_options["option_3"])


def initializing_game() -> None:
    clear()
    time.sleep(0.30)
    show_title_screen()
    time.sleep(2.5)
    show_trasition_screen()
    press_valid(['\r', '\n'])
