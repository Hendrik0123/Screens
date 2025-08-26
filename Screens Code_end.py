import pyautogui
import keyboard
import time
import ctypes
import threading
import tkinter as tk
import random

# Konsole ausblenden
ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 6)

# Erstelle ein minimiertes GUI-Fenster mit zufälligem Namen
def create_minimized_window():
    root = tk.Tk()
    root.title("Half-Life 3 Dev-Build")
    #root.title("Quantenphysikalischer RAM-Booster")
    root.geometry("200x50+9999+9999")  # Außerhalb des sichtbaren Bereichs platzieren
    root.iconify()  # Sofort minimieren
    root.mainloop()

# Starte das GUI-Fenster in einem eigenen Thread
threading.Thread(target=create_minimized_window, daemon=True).start()

# Globale Steuerungsvariable für das Skript
running = True

def duplicate_screen():
    # Mausposition speichern
    currentmousex, currentmousey = pyautogui.position()
    prev_pos = currentmousex, currentmousey

    # Windows-Taste + P drücken
    with pyautogui.hold('win'):
        time.sleep(0.1)
        pyautogui.press('p')

    time.sleep(0.5)
    pyautogui.moveTo(1750, 750, duration=0.15, tween=pyautogui.easeInOutQuad)
    pyautogui.doubleClick()
    time.sleep(0.1)
    pyautogui.press('esc')
    pyautogui.moveTo(prev_pos)


def extend_screen():
    # Mausposition speichern
    currentmousex, currentmousey = pyautogui.position()
    prev_pos = currentmousex, currentmousey

    # Windows-Taste + P drücken
    with pyautogui.hold('win'):
        time.sleep(0.1)
        pyautogui.press('p')

    time.sleep(0.5)
    pyautogui.moveTo(1800, 800, duration=0.15, tween=pyautogui.easeInOutQuad)
    pyautogui.doubleClick()
    time.sleep(0.1)
    pyautogui.press('esc')
    pyautogui.moveTo(prev_pos)


# Hotkeys überwachen
def monitor_hotkeys():
    global running

    while running:
        if keyboard.is_pressed('Page Up'):
            duplicate_screen()
            time.sleep(1)  # Verzögerung, um mehrfaches Auslösen zu vermeiden

        elif keyboard.is_pressed('Page Down'):
            extend_screen()
            time.sleep(1)

        elif keyboard.is_pressed('end'):
            running = False
            break


# Starte das Hotkey-Monitoring
hotkey_thread = threading.Thread(target=monitor_hotkeys)
hotkey_thread.start()

# Warte, bis der Thread endet
hotkey_thread.join()