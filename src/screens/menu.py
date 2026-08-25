from src.terminal.display import clear, push_down
from src.dispatch import dispatch
from src.data.loader import get_texts
from src.screens.settings import show_language_screen
from src.screens.credits import show_credit_screen
import time
import sys


def save_and_exit_placeholder() -> None:
    print("Saindo... (save ainda não implementado)")
    sys.exit()
    return


def start_new_game_placeholder() -> None:
    print("Iniciando novo jogo... (criação de personagem ainda não",
          "implementada)")


def fisrt_history_placeholder() -> None:
    print("Saindo... (ainda não implementado)")
    return


def show_menu_screen() -> int:
    clear()
    texts = get_texts()
    menu_texts = texts["screens"]["menu"]
    name = texts["common"]
    push_down(2)
    print(name["game_name"].center(45))
    push_down(5)
    print(menu_texts["option_1"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(menu_texts["option_2"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(menu_texts["option_3"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(menu_texts["option_4"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(menu_texts["option_5"].center(50))
    push_down(5)
    actions = {
               '1': state_start_game,
               '2': show_saves_list,
               '3': show_lore_page,
               '4': show_setting_screen,
               '5': ask_to_exit
               }
    dispatch(actions)


def state_start_game() -> int:
    clear()
    texts = get_texts()
    time.sleep(0.15)
    start_game_texts = texts["screens"]["start_game"]
    name = texts["common"]
    push_down(2)
    print(name["game_name"].center(45))
    push_down(5)
    print(start_game_texts["option_1"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(start_game_texts["option_2"].center(50))
    push_down(2)
    actions = {'1': start_new_game_placeholder,
               '\x1b': show_menu_screen}
    dispatch(actions)


def show_saves_list() -> int:
    clear()
    texts = get_texts()
    time.sleep(0.15)
    saves_texts = texts["screens"]["saves"]
    name = texts["common"]
    push_down(2)
    print(name["game_name"].center(45))
    push_down(5)
    print(saves_texts["slot_1"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(saves_texts["slot_2"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(saves_texts["slot_3"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(saves_texts["slot_4"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(saves_texts["option_1"].center(50))
    push_down(2)
    actions = {'\x1b': show_menu_screen}
    dispatch(actions)


def show_lore_page() -> int:
    clear()
    texts = get_texts()
    time.sleep(0.15)
    lore_texts = texts["screens"]["lore"]
    name = texts["common"]
    push_down(2)
    print(name["game_name"].center(45))
    push_down(5)
    print(lore_texts["stories"][0]["title_1"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(lore_texts["option_1"].center(50))
    push_down(3)
    actions = {'1': fisrt_history_placeholder,
               '\x1b': show_menu_screen}
    dispatch(actions)


def show_setting_screen() -> str:
    clear()
    texts = get_texts()
    time.sleep(0.15)
    settings_texts = texts["screens"]["config"]
    name = texts["common"]
    push_down(2)
    print(name["game_name"].center(45))
    push_down(5)
    print(settings_texts["option_1"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(settings_texts["option_2"].center(50))
    push_down(2)
    time.sleep(0.15)
    print(settings_texts["option_3"].center(50))
    push_down(2)

    def go_to_language():
        show_language_screen(show_setting_screen)

    def go_to_credits():

        show_credit_screen(show_setting_screen)

    actions = {'1': go_to_language,
               '2': go_to_credits,
               '\x1b': show_menu_screen}
    dispatch(actions)


def ask_to_exit():
    clear()
    texts = get_texts()
    time.sleep(0.15)
    exit_texts = texts["screens"]["exit"]
    name = texts["common"]
    push_down(2)
    print(name["game_name"].center(45))
    push_down(5)
    print(exit_texts["option_1"].center(50))
    push_down(2)
    time.sleep(0.15)
    push_down(2)
    print(exit_texts["option_2"].center(50))
    push_down(5)
    actions = {'1': save_and_exit_placeholder,
               '\x1b': show_menu_screen}
    dispatch(actions)
