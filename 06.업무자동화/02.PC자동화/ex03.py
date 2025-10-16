import pyautogui

window = pyautogui.getWindowsWithTitle('제목 없음')[0]
window.activate()

pyautogui.write('12345')
pyautogui.write(['T', 'E', 'S', 'T', 'left', 'left', '-', 'right', 'right', 'enter'])

pyautogui.keyDown('shift')
pyautogui.press('4')
pyautogui.keyUp('shift')

pyautogui.hotkey('shift', '4')

