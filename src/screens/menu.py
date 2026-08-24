from src.terminal.display import clear
from src.dispatch import dispatch
from src.data.loader import texts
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
    menu_texts = texts["screens"]["menu"]
    print(menu_texts["option_1"])
    time.sleep(0.15)
    print(menu_texts["option_2"])
    time.sleep(0.15)
    print(menu_texts["option_3"])
    time.sleep(0.15)
    print(menu_texts["option_4"])
    time.sleep(0.15)
    print(menu_texts["option_5"])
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
    time.sleep(0.15)
    start_game_texts = texts["screens"]["start_game"]
    print(start_game_texts["option_1"])
    time.sleep(0.15)
    print(start_game_texts["option_2"])
    actions = {'1': start_new_game_placeholder,
               '\x1b': show_menu_screen}
    dispatch(actions)


def show_saves_list() -> int:
    clear()
    time.sleep(0.15)
    saves_texts = texts["screens"]["saves"]
    print(saves_texts["slot_1"])
    time.sleep(0.15)
    print(saves_texts["slot_2"])
    time.sleep(0.15)
    print(saves_texts["slot_3"])
    time.sleep(0.15)
    print(saves_texts["slot_4"])
    time.sleep(0.15)
    print(saves_texts["option_1"])
    actions = {'\x1b': show_menu_screen}
    dispatch(actions)


def show_lore_page() -> int:
    clear()
    time.sleep(0.15)
    lore_texts = texts["screens"]["lore"]
    print(lore_texts["stories"][0]["title_1"])
    time.sleep(0.15)
    print(lore_texts["option_1"])
    print()
    actions = {'1': fisrt_history_placeholder,
               '\x1b': show_menu_screen}
    dispatch(actions)


def show_setting_screen() -> str:
    clear()
    time.sleep(0.15)
    settings_texts = texts["screens"]["config"]
    print(settings_texts["option_1"])
    time.sleep(0.15)
    print(settings_texts["option_2"])
    time.sleep(0.15)
    print(settings_texts["option_3"])
    actions = {'\x1b': show_menu_screen}
    dispatch(actions)


def ask_to_exit():
    clear()
    time.sleep(0.15)
    exit_texts = texts["screens"]["exit"]
    print(exit_texts["option_1"])
    time.sleep(0.15)
    print(exit_texts["option_2"])
    actions = {'1': save_and_exit_placeholder,
               '\x1b': show_menu_screen}
    dispatch(actions)
