import pyautogui
import time

def spotify_play():
    pyautogui.press('playpause')  # ou ctrl + alt + p se configurar atalho

def spotify_pause():
    pyautogui.press('playpause')

def spotify_next():
    pyautogui.hotkey('ctrl', 'right')

def spotify_prev():
    pyautogui.hotkey('ctrl', 'left')

def spotify_volume(nivel):
    pyautogui.press('volumemute', presses=1)  # ajuste manual se quiser
    # ou use pycaw para controle preciso de volume

def spotify_buscar(musica):
    pyautogui.hotkey('win', 's')  # abre busca windows
    time.sleep(0.5)
    pyautogui.write(f"spotify {musica}")
    time.sleep(1)
    pyautogui.press('enter')