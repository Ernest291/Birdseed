from webbrowser import get

from assets import arts 
import time
import os
from Stages import *
# arts.show_status()
def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

for _ in range(11):
    arts.win_ascii()
    time.sleep(0.5)
    clear_screen()
    time.sleep(0.5)

# print(list(Stage1["Enemies"])[1])


