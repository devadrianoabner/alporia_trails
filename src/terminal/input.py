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


def press_valid(valids: list[str]) -> str:
    if os.name == 'nt':
        while True:
            if msvcrt.kbhit():
                key = msvcrt.getch().decode('utf-8', errors='ignore')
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
