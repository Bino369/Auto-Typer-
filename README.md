# Auto Typer

A simple Python script that simulates real keyboard typing into any targeted window (such as Notepad, text editors, chat applications, etc.) repeated for a specified number of iterations.

## Features

- **Custom Text Input**: Enter any string of text to auto-type.
- **Repetition Count**: Specify how many times the text should be repeated.
- **5-Second Countdown**: Gives you enough time to switch focus to your target application window.
- **Automatic Line Breaks**: Automatically presses `Enter` after each line.
- **Real-Time Progress**: Displays progress in the terminal (e.g., `Typed 5/100`).
- **Fail-Safe Mechanism**: Employs PyAutoGUI's fail-safe feature (move mouse to screen corner) and supports `Ctrl+C` interruption to abort typing anytime.

## Requirements & Installation

Make sure you have Python 3 installed. Install the required dependency via `pip`:

```bash
pip install pyautogui
```

## How to Use

1. Run the script:
   ```bash
   python auto_typer.py
   ```
2. Enter the text string you want to repeat.
3. Enter the number of times you want to repeat it.
4. During the 5-second countdown, click into your target window (e.g., Notepad).
5. Watch Auto Typer type your text automatically line by line!

## Safety / Aborting

If you need to stop the typer immediately:
- Move your mouse pointer to any of the 4 corners of your screen (PyAutoGUI Fail-Safe trigger).
- Press `Ctrl + C` in the terminal.
