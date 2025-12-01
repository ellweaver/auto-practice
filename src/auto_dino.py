import pyautogui


print("press Ctrl-C to quit")
try:
    while True:
        x, y = pyautogui.position()
        pixelColor = pyautogui.screenshot().getpixel((x, y))

        if pixelColor==(83,83,83):
            pyautogui.press('space')

except KeyboardInterrupt:
    print("\nDone ")