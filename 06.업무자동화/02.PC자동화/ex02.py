import pyautogui

# pyautogui.sleep(2)
# aw = pyautogui.getActiveWindow()
# print(aw.title)
# print(aw.size)

# pyautogui.click(aw.left+50, aw.top+100, duration=1)

# for w in pyautogui.getAllWindows():
#     print(w)

windows = pyautogui.getWindowsWithTitle('제목없음')
for w in windows:
    print(w)

w1 = windows[0]
if w1.isActive == False:
    w1.activate()