# Installation instructions:
# pip install pyautogui

import time
import pyautogui


def main():
    print("=== Auto Typer ===")
    
    # 1. Ask the user to input a text string
    text = input("Enter the text to type: ")
    
    # 2. Ask the user to input how many times to repeat it
    while True:
        try:
            count = int(input("Enter how many times to repeat: "))
            if count <= 0:
                print("Please enter a positive integer.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    # 3. Give a 5-second countdown so the user can click into a target window
    print("\nSwitch to your target window (e.g., Notepad)!")
    for i in range(5, 0, -1):
        print(f"Starting in {i}...", flush=True)
        time.sleep(1)

    print("\nTyping started...\n", flush=True)

    # 4, 5 & 6. Simulate keyboard typing, press Enter after each, and print progress
    try:
        for i in range(1, count + 1):
            pyautogui.typewrite(text)
            pyautogui.press("enter")
            print(f"Typed {i}/{count}", flush=True)
    except pyautogui.FailSafeException:
        print("\nFail-safe triggered (mouse moved to corner)! Typing cancelled.")
    except KeyboardInterrupt:
        print("\nStopped by user.")
    else:
        print("\nFinished typing successfully!")


if __name__ == "__main__":
    main()
