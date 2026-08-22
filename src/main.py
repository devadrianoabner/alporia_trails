#!/usr/bin/env python3
import os
import time
from contextlib import contextmanager
import signal
import sys
if os.name == 'nt':
    import msvcrt
else:
    import termios
    import tty

    def clear():
        os.system('cls' if os.name == 'nt' else 'clear')


@contextmanager
# Method to prevent user from ending the exam using ctrl
def block_signals():
    o_sigint = signal.getsignal(signal.SIGINT)
    o_sigquit = signal.getsignal(signal.SIGQUIT)

    def do_noth(*args):
        pass
    signal.signal(signal.SIGINT, do_noth)
    signal.signal(signal.SIGQUIT, do_noth)
    try:
        yield
    finally:
        signal.signal(signal.SIGINT, o_sigint)
        signal.signal(signal.SIGQUIT, o_sigquit)


def press_enter():
    if os.name == 'nt':
        while True:
            if msvcrt.kbhit():
                key = msvcrt.getch()
                if key == b'\r':
                    break
            time.sleep(0.01)
    else:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            while True:
                ch = sys.stdin.read(1)
                if ch == '\r' or ch == '\n':
                    break
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def press_valid(valids: list[str]) -> str:
    if os.name == 'nt':
        while True:
            if msvcrt.kbhit():
                key = msvcrt.getch()
                if key in valids:
                    return key
            time.sleep(0.01)
    else:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(fd)
            while True:
                ch = sys.stdin.read(1)
                if ch in valids:
                    return ch
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


def show_title_screen() -> None:
    alporia = r"""
 ▗▄▖     ▗▖       ▗▄▄▖      ▗▄▖     ▗▄▄▖     ▗▄▄▄▖     ▗▄▖ 
▐▌ ▐▌    ▐▌       ▐▌ ▐▌    ▐▌ ▐▌    ▐▌ ▐▌      █      ▐▌ ▐▌
▐▛▀▜▌    ▐▌       ▐▛▀▘     ▐▌ ▐▌    ▐▛▀▚▖      █      ▐▛▀▜▌
▐▌ ▐▌    ▐▙▄▄▖    ▐▌       ▝▚▄▞▘    ▐▌ ▐▌    ▗▄█▄▖    ▐▌ ▐▌
"""
    tales = r"""
                ▗▄▄▄▖▗▄▖ ▗▖   ▗▄▄▄▖ ▗▄▄▖                   
                  █ ▐▌ ▐▌▐▌   ▐▌   ▐▌                      
                  █ ▐▛▀▜▌▐▌   ▐▛▀▀▘ ▝▀▚▖                   
                  █ ▐▌ ▐▌▐▙▄▄▖▐▙▄▄▖▗▄▄▞▘                   
                                                           
"""
    print(alporia)
    time.sleep(1)
    print(tales)


def show_subtitle_screen() -> None:
    sub_title = r"""
Ｃｒｅａｔｅｄ  ｂｙ：  Ａｄｒｉａｎｏ  Ａｂｎｅｒ
ｌｏｇｉｎ：  ａｄｒｉａｎｄａ            
"""
    print(sub_title)


def show_trasition_screen() -> None:
    clear()
    comand = r"""
                ██████╗ ██████╗ ███████╗███████╗███████╗    ███████╗███╗   ██╗████████╗███████╗██████╗ 
                ██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝    ██╔════╝████╗  ██║╚══██╔══╝██╔════╝██╔══██╗
                ██████╔╝██████╔╝█████╗  ███████╗███████╗    █████╗  ██╔██╗ ██║   ██║   █████╗  ██████╔╝
                ██╔═══╝ ██╔══██╗██╔══╝  ╚════██║╚════██║    ██╔══╝  ██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗
                ██║     ██║  ██║███████╗███████║███████║    ███████╗██║ ╚████║   ██║   ███████╗██║  ██║
                ╚═╝     ╚═╝  ╚═╝╚══════╝╚══════╝╚══════╝    ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
                                                                                                        
                            ████████╗ ██████╗     ██████╗ ███████╗ ██████╗ ██╗███╗   ██╗               
                            ╚══██╔══╝██╔═══██╗    ██╔══██╗██╔════╝██╔════╝ ██║████╗  ██║               
                               ██║   ██║   ██║    ██████╔╝█████╗  ██║  ███╗██║██╔██╗ ██║               
                               ██║   ██║   ██║    ██╔══██╗██╔══╝  ██║   ██║██║██║╚██╗██║               
                               ██║   ╚██████╔╝    ██████╔╝███████╗╚██████╔╝██║██║ ╚████║               
                               ╚═╝    ╚═════╝     ╚═════╝ ╚══════╝ ╚═════╝ ╚═╝╚═╝  ╚═══╝               
    """
    print(comand)
    game_name = r"""


                                               ＡＬＰＯＲＩＡ  ＴＡＬＥＳ




   """
    print(game_name)


def initializing_game() -> None:
    clear()
    time.sleep(1)
    show_title_screen()
    time.sleep(1)
    show_subtitle_screen()
    time.sleep(2)
    show_trasition_screen()


def show_menu_screen() -> int:
    clear()
    title = r"""
                                        ＡＬＰＯＲＩＡ  ＴＡＬＥＳ
"""
    option_1 = r"""


                        1－ｎｅｗ ｇａｍｅ

"""
    option_2 = r"""
                        2－ｌｏａｄ ｓａｖｅ

"""
    option_3 = r"""
                        3－ｌｏｒｅ

"""
    option_4 = r"""
                        4－ｃｒｅｄｉｔｓ

"""
    option_5 = r"""
                        5－ｅｘｉｔ

"""
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(option_2)
    time.sleep(0.25)
    print(option_3)
    time.sleep(0.25)
    print(option_4)
    time.sleep(0.25)
    print(option_5)
    choice = press_valid(['1', '2', '3', '4', '5'])
    return choice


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
                                                  ｅｎｔｅｒ  
                                            ｂａｃｋ  ｔｏ  ｍｅｎｕ




    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(option_2)
    choice = press_valid(['1', '\r', '\n'])
    return choice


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
                                                  ｅｎｔｅｒ  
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
    choice = press_valid(['1', '2', '3', '4', '\r', '\n'])
    return choice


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
                                                  ｅｎｔｅｒ  
                                            ｂａｃｋ  ｔｏ  ｍｅｎｕ
    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(exit)
    choice = press_valid(['1', '\n', '\r'])
    return choice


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
                           
                                                  ｅｎｔｅｒ  
                                            ｂａｃｋ  ｔｏ  ｍｅｎｕ




    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(option_2)
    choice = press_valid(['\n', '\r'])
    return choice


def ask_to_exit() -> str:
    clear()
    time.sleep(0.25)
    title = r"""
                                            ＡＬＰＯＲＩＡ  ＴＡＬＥＳ
    """
    option_1 = r"""
    
    
                                        Ｐｒｅｓｓ  ｅｓｃ  ｆｏｒ  ｓａｖｅ  
                                                 ａｎｄ  ｅｘｉｔ
    
    """
    option_2 = r"""
                           
                                                  ｅｎｔｅｒ  
                                            ｂａｃｋ  ｔｏ  ｍｅｎｕ




    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(option_2)
    choice = press_valid(['1', '\x1b'])
    return choice


def std_state(key: str) -> str:
    if key == '1':
        return state_start_game()
    if key == '2':
        return show_saves_list()
    if key == '3':
        return show_lore_page()
    if key == '4':
        return show_credits_screen()
    if key == '5':
        return ask_to_exit()


if __name__ == "__main__":
    with block_signals():
        initializing_game()
        press_enter()
        choice = show_menu_screen()
        std_state(choice)
