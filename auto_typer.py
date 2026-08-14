import sys
import time
import pyautogui

# macOS PyAutoGUI speed & event queue optimizations
pyautogui.PAUSE = 0.01

IS_MAC = sys.platform == "darwin"


def check_mac_accessibility():
    if IS_MAC:
        print("\n[macOS Notice] If typing does not register, ensure Accessibility permission is enabled:")
        print("System Settings -> Privacy & Security -> Accessibility -> Enable Terminal / IDE\n")


def run_cli():
    print("=== Auto Typer (CLI Mode) ===")
    check_mac_accessibility()

    while True:
        text = input("\nEnter the text to type (or 'q' to quit): ").strip()
        if text.lower() == "q":
            print("Exiting Auto Typer. Goodbye!")
            break
        if not text:
            print("Text cannot be empty.")
            continue

        while True:
            try:
                count = int(input("Enter how many times to repeat: "))
                if count <= 0:
                    print("Please enter a positive integer.")
                    continue
                break
            except ValueError:
                print("Invalid input. Please enter a valid number.")

        print("\nSwitch to your target window (e.g., TextEdit, Notes, VS Code, Chat app)!")
        for i in range(5, 0, -1):
            print(f"Starting in {i}...", flush=True)
            time.sleep(1)

        print("\nTyping started...\n", flush=True)

        use_clipboard = IS_MAC and any(ord(c) > 127 for c in text)
        if use_clipboard:
            try:
                import pyperclip

                pyperclip.copy(text)
            except ImportError:
                use_clipboard = False

        try:
            for i in range(1, count + 1):
                if use_clipboard:
                    pyautogui.hotkey("command", "v")
                else:
                    pyautogui.typewrite(text, interval=0.005)

                time.sleep(0.05)
                pyautogui.press("enter")
                time.sleep(0.05)
                print(f"Typed {i}/{count}", flush=True)
        except pyautogui.FailSafeException:
            print("\nFail-safe triggered (mouse moved to corner)! Typing cancelled.")
        except KeyboardInterrupt:
            print("\nStopped by user.")
        else:
            print("\nFinished typing successfully!")

        print("\n" + "=" * 35)


def main():
    if "--cli" in sys.argv:
        run_cli()
    else:
        try:
            from auto_typer_gui import launch_gui
            launch_gui()
        except Exception:
            run_cli()


if __name__ == "__main__":
    main()
