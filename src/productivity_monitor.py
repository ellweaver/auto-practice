import pyautogui

try:
    while True:
        pyautogui.move(1,0,duration=0.1)
        pyautogui.sleep(600)
        pyautogui.move(-1,0,duration=0.1)
        pyautogui.sleep(600)
except KeyboardInterrupt:
    print("\nDone ")
