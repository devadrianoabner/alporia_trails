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
\n\n\n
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


                        １－ｎｅｗ ｇａｍｅ

"""
    option_2 = r"""
                        ２－ｌｏａｄ ｓａｖｅ

"""
    option_3 = r"""
                        ３－ｌｏｒｅ

"""
    option_4 = r"""
                        ４－ｃｒｅｄｉｔｓ

"""
    option_5 = r"""
                        ５－ｅｘｉｔ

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
    
    
                            １－ｎｅｗ ｇａｍｅ
    
    """
    option_2 = r"""
                            ２－ｂａｃｋ ｔｏ ｍｅｎｕ




    """
    print(title)
    time.sleep(0.25)
    print(option_1)
    time.sleep(0.25)
    print(option_2)
    choice = press_valid(['1', '2'])
    return choice


def show_saves_list() -> int:
    clear()
    time.sleep(0.25)
    title = r"""
                                            ＡＬＰＯＲＩＡ  ＴＡＬＥＳ
    """
    option_1 = r"""
    
    
                            １－  ｅｍｐｔｙ
    
    """
    option_2 = r"""
                            ２－  ｅｍｐｔｙ
    """

    option_3 = r"""
                            ３－  ｅｍｐｔｙ

    """
    option_4 = r"""
                            ４－  ｅｍｐｔｙ

    """
    option_5 = r"""
                            ５－  ｅｍｐｔｙ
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
    choice = press_valid(['1', '2', '3', '4', '5'])
    return choice


def show_lore_page() -> int:
    clear()
    time.sleep(0.25)
    title = r"""
                                            ＡＬＰＯＲＩＡ  ＴＡＬＥＳ
    """
    option_1 = r"""
    
    
                            １－ ｔｈｅ ｂｅｇｉｎｎｉｎｇ
    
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
    choice = press_valid(['1', '2', '3', '4', '5'])
    return choice


def std_state(key: str) -> str:
    if key == '1':
        state_start_game()
    if key == '2':
        show_saves_list()
    if key == '3':
        show_lore_page()


if __name__ == "__main__":
    with block_signals():
        initializing_game()
        press_enter()
        show_menu_screen()
        std_state()
