import pyautogui
from time import sleep


def scroll(howmany):
    for i in range(int(howmany)):
        sleep(5)
        print(i)
        # Go to next video
        pyautogui.click(1056,484)

if __name__ == "__main__":
    howmany = 120
    scroll(howmany)