import pyautogui
import time
time.sleep(4)
count=1
while count<18:
    pyautogui.typewrite("hello richaa")
    pyautogui.press("enter")
    count+=1
