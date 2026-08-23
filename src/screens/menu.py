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
    time.sleep(0.25)
    print(menu_texts["option_2"])
    time.sleep(0.25)
    print(menu_texts["option_3"])
    time.sleep(0.25)
    print(menu_texts["option_4"])
    time.sleep(0.25)
    print(menu_texts["option_5"])
    actions = {
               '1': state_start_game,
               '2': show_saves_list,
               '3': show_lore_page,
               '4': show_credits_screen,
               '5': ask_to_exit
               }
    dispatch(actions)


def state_start_game() -> int:
    clear()
    time.sleep(0.25)
    title = r"""
                                            ＡＬＰＯＲＩＡ  ＴＡＬＥＳ
    """
    option_1 = r"""
    
    
                            1－ｎｅｗ ｇａｍｅ
    
    """
    option_2 = r"""
                                                   ｅ ｓ ｃ           
                                            ｂａｃｋ  ｔｏ  ｍｅｎｕ




    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(option_2)
    actions = {'1': start_new_game_placeholder,
               '2': show_menu_screen}
    dispatch(actions)


def show_saves_list() -> int:
    clear()
    time.sleep(0.25)
    title = r"""
                                            ＡＬＰＯＲＩＡ  ＴＡＬＥＳ
    """
    option_1 = r"""
    
    
                            1－  ｅｍｐｔｙ
    
    """
    option_2 = r"""
                            2－  ｅｍｐｔｙ
    """

    option_3 = r"""
                            3－  ｅｍｐｔｙ

    """
    option_4 = r"""
                            4－  ｅｍｐｔｙ

    """
    option_5 = r"""
                                                   ｅ ｓ ｃ           
                                            ｂａｃｋ  ｔｏ  ｍｅｎｕ
    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(option_2)
    print(option_3)
    time.sleep(0.25)
    print(option_4)
    time.sleep(0.25)
    print(option_5)
    actions = {'\x1b': show_menu_screen}
    dispatch(actions)


def show_lore_page() -> int:
    clear()
    time.sleep(0.25)
    title = r"""
                                            ＡＬＰＯＲＩＡ  ＴＡＬＥＳ
    """
    option_1 = r"""
    
    
                            1－ ｔｈｅ ｂｅｇｉｎｎｉｎｇ
    
    """
    exit = r"""
                                                   ｅ ｓ ｃ           
                                            ｂａｃｋ  ｔｏ  ｍｅｎｕ
    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(exit)
    actions = {'1': fisrt_history_placeholder,
               '\x1b': show_menu_screen}
    dispatch(actions)


def show_credits_screen() -> str:
    clear()
    time.sleep(0.25)
    title = r"""
                                            ＡＬＰＯＲＩＡ  ＴＡＬＥＳ
    """
    option_1 = r"""
    
    
                                                Em construção
    
    """
    option_2 = r"""
                           
                                                   ｅ ｓ ｃ           
                                            ｂａｃｋ  ｔｏ  ｍｅｎｕ




    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(option_2)
    actions = {'\x1b': show_menu_screen}
    dispatch(actions)


def ask_to_exit():
    clear()
    time.sleep(0.25)
    title = r"""
                                            ＡＬＰＯＲＩＡ  ＴＡＬＥＳ
    """
    option_1 = r"""
    
    
                                        Ｐｒｅｓｓ  1  ｆｏｒ  ｓａｖｅ  
                                                 ａｎｄ  ｅｘｉｔ
    
    """
    option_2 = r"""
                           
                                                   ｅ ｓ ｃ           
                                            ｂａｃｋ  ｔｏ  ｍｅｎｕ




    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(option_2)
    actions = {'1': save_and_exit_placeholder,
               '\x1b': show_menu_screen}
    dispatch(actions)
