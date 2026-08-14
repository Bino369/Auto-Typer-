import time
import pyautogui


def main():
    print("=== Auto Typer ===")

    text = input("Enter the text to type: ")

    while True:
        try:
            count = int(input("Enter how many times to repeat: "))
            if count <= 0:
                print("Please enter a positive integer.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")

    print("\nSwitch to your target window (e.g., Notepad)!")
    for i in range(5, 0, -1):
        print(f"Starting in {i}...", flush=True)
        time.sleep(1)

    print("\nTyping started...\n", flush=True)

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
