import pyautogui
import time

pyautogui.PAUSE = 1
pyautogui.FAILSAFE = True

pyautogui.press('win')
pyautogui.write('chrome')
pyautogui.press('enter')
time.sleep(3)

pyautogui.click(x=561, y=48)
pyautogui.write('http://youtube.com')
pyautogui.press('enter')
time.sleep(3)
