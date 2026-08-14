# Auto Typer (GUI Panel)

A desktop **Graphical User Interface (GUI)** application optimized for macOS and Windows that simulates real keyboard typing into any targeted window (such as TextEdit, Notes, VS Code, Notepad, Slack, etc.) repeated for a specified number of iterations.

---

## 🚀 Quick Start (Copy-Paste Commands)

###  macOS

Run these commands in your **Terminal**:

```bash
# 1. Clone interface branch & navigate into directory
git clone -b interface https://github.com/Bino369/Auto-Typer-.git
cd Auto-Typer-

# 2. Create & activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# 3. Install required libraries
pip install pyautogui pyperclip

# 4. Open Auto Typer GUI Panel
python auto_typer_gui.py
```

> **Important for macOS Users**:  
> PyAutoGUI requires Accessibility permissions to control the keyboard:  
> **System Settings -> Privacy & Security -> Accessibility** -> Enable **Terminal** / **iTerm** / **VS Code**.

---

### 🪟 Windows

Run these commands in **Command Prompt (cmd)** or **PowerShell**:

```cmd
:: 1. Clone interface branch & navigate into directory
git clone -b interface https://github.com/Bino369/Auto-Typer-.git
cd Auto-Typer-

:: 2. Create & activate virtual environment
python -m venv .venv
.venv\Scripts\activate

:: 3. Install required libraries
pip install pyautogui pyperclip

:: 4. Open Auto Typer GUI Panel
python auto_typer_gui.py
```

---

## ✨ Features

- **Graphical User Interface (GUI Panel)**: Clean desktop UI with text input, count settings, countdown delay timer, progress bar, Start, and Stop controls.
- **Custom Text Input**: Enter any string of text to auto-type.
- **Repetition Count**: Specify how many times the text should be repeated.
- **Custom Countdown**: Gives you enough time to switch focus to your target application window.
- **macOS & Windows Optimizations**:
  - Adjusted event queue pause (`0.01s`) and character interval (`0.005s`) for smooth, fast typing.
  - Automatic clipboard paste fallback (`Cmd+V` / `Ctrl+V`) for non-ASCII/Unicode characters.
  - Helpful macOS Accessibility permission checks.
- **Automatic Line Breaks**: Automatically presses `Enter` after each line.
- **Real-Time Progress**: Displays progress bar & status (`Typed 5/100`).
- **Fail-Safe Mechanism**: Employs PyAutoGUI's fail-safe feature (move mouse to screen corner) and supports Emergency Stop.

---

## 🛡️ Safety / Aborting

If you need to stop the typer immediately:
- **Stop Button**: Click the **Stop** button in the GUI window.
- **Mouse Corner Fail-Safe**: Move your mouse pointer to any of the 4 corners of your screen to trigger emergency abort.
- **Terminal Interruption**: Press `Ctrl + C` in your terminal window.
