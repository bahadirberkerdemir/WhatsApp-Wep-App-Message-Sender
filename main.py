import pyautogui
import time
import webbrowser
import pyperclip


contacts = []
while True:
    newContact = input("Please enter a phone number starting with '+' and country code (Enter 0 to exit): ")
    if not newContact == '0':
        contacts.append(newContact)
    else:
        break



print("Action will start soon, please do not interfere")
time.sleep(5)

for number in contacts:
    webbrowser.open(f"whatsapp://send?phone={number}")
    time.sleep(5)
    message = "This message is sent with python and here is your phone number: " + number
    pyperclip.copy(message)

    pyautogui.hotkey('ctrl', 'v')

    pyautogui.press('enter')
    time.sleep(0.5)

    print(f"Message is successfully sent to  {number}")

    time.sleep(5)

print("All the messages are sent")