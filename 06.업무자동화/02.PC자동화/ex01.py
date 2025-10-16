import pyautogui

# pyautogui.sleep(2)
# p = pyautogui.position()
# print(p)

pyautogui.sleep(2)
# pyautogui.moveTo(3324, 169, duration=2)
#pyautogui.click(pyautogui.moveTo(3324, 169, duration=2))

#pyautogui.mouseInfo()

# pyautogui.sleep(2)
# print(pyautogui.position())

# pyautogui.moveTo(23, 30, duration=0.5)
# pyautogui.move(100, 100, duration=0.5)


# pyautogui.sleep(2)
# print(pyautogui.position())

pyautogui.sleep(2)
manage = pyautogui.locateOnScreen('data/manage.png')
print(manage)
pyautogui.click(manage)

# p = pyautogui.position()
# pyautogui.click(p.x, p.y)

# pyautogui.moveTo(p.x, p.y, duration=0.5)
# pyautogui.drag(100, 100, duration=0.5)

