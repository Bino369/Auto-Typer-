# Auto Typer

A Python script optimized for macOS and Windows that simulates real keyboard typing into any targeted window (such as TextEdit, Notes, VS Code, Notepad, Slack, etc.) repeated for a specified number of iterations.

---

## 🚀 Quick Start (Copy-Paste Commands)

###  macOS

Run these commands in your **Terminal**:

```bash
# 1. Clone repository & navigate into directory
git clone https://github.com/Bino369/Auto-Typer-.git
cd Auto-Typer-

# 2. Create & activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install required library
pip install pyautogui pyperclip

# 4. Run Auto Typer
python auto_typer.py
```

> **Important for macOS Users**:  
> PyAutoGUI requires Accessibility permissions to control the keyboard:  
> **System Settings -> Privacy & Security -> Accessibility** -> Enable **Terminal** / **iTerm** / **VS Code**.

---

### 🪟 Windows

Run these commands in **Command Prompt (cmd)** or **PowerShell**:

```cmd
:: 1. Clone repository & navigate into directory
git clone https://github.com/Bino369/Auto-Typer-.git
cd Auto-Typer-

:: 2. Create & activate virtual environment
python -m venv .venv
.venv\Scripts\activate

:: 3. Install required library
pip install pyautogui pyperclip

:: 4. Run Auto Typer
python auto_typer.py
```

---

## ✨ Features

- **Custom Text Input**: Enter any string of text to auto-type.
- **Repetition Count**: Specify how many times the text should be repeated.
- **5-Second Countdown**: Gives you enough time to switch focus to your target application window.
- **macOS & Windows Optimizations**:
  - Adjusted event queue pause (`0.01s`) and character interval (`0.005s`) for smooth, fast typing.
  - Automatic clipboard paste fallback (`Cmd+V` / `Ctrl+V`) for non-ASCII/Unicode characters.
  - Helpful macOS Accessibility permission checks.
- **Automatic Line Breaks**: Automatically presses `Enter` after each line.
- **Real-Time Progress**: Displays progress in the terminal (e.g., `Typed 5/100`).
- **Fail-Safe Mechanism**: Employs PyAutoGUI's fail-safe feature (move mouse to screen corner) and supports `Ctrl+C` interruption to abort typing anytime.

---

## 🛡️ Safety / Aborting

If you need to stop the typer immediately:
- **Mouse Corner Fail-Safe**: Move your mouse pointer to any of the 4 corners of your screen to abort.
- **Terminal Interruption**: Press `Ctrl + C` in your terminal window.
