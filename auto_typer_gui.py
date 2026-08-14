import sys
import time
import threading
import tkinter as tk
from tkinter import ttk, messagebox
import pyautogui

# macOS PyAutoGUI speed & event queue optimizations
pyautogui.PAUSE = 0.01
IS_MAC = sys.platform == "darwin"


class AutoTyperGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Typer GUI")
        self.root.geometry("460x520")
        self.root.resizable(False, False)

        self.is_typing = False
        self.stop_requested = False

        self._build_ui()

    def _build_ui(self):
        style = ttk.Style()
        style.theme_use("clam")

        main_frame = ttk.Frame(self.root, padding=20)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Title Header
        title_label = ttk.Label(
            main_frame, text="⚡ Auto Typer", font=("Helvetica", 18, "bold")
        )
        title_label.pack(pady=(0, 5))

        # Mac notice if applicable
        if IS_MAC:
            mac_info = ttk.Label(
                main_frame,
                text="Note: Grant Accessibility permission in System Settings if keys do not register.",
                font=("Helvetica", 9),
                foreground="gray",
                wraplength=400,
            )
            mac_info.pack(pady=(0, 10))

        # Text input label & field
        ttk.Label(main_frame, text="Text to Type:", font=("Helvetica", 10, "bold")).pack(
            anchor=tk.W, pady=(5, 2)
        )
        self.text_entry = ttk.Entry(main_frame, font=("Helvetica", 11))
        self.text_entry.pack(fill=tk.X, pady=(0, 10))
        self.text_entry.insert(0, "Hello World!")

        # Repetition Count
        ttk.Label(
            main_frame, text="Repeat Count:", font=("Helvetica", 10, "bold")
        ).pack(anchor=tk.W, pady=(5, 2))
        self.count_entry = ttk.Entry(main_frame, font=("Helvetica", 11))
        self.count_entry.pack(fill=tk.X, pady=(0, 10))
        self.count_entry.insert(0, "10")

        # Countdown Seconds
        ttk.Label(
            main_frame, text="Countdown (seconds):", font=("Helvetica", 10, "bold")
        ).pack(anchor=tk.W, pady=(5, 2))
        self.delay_entry = ttk.Entry(main_frame, font=("Helvetica", 11))
        self.delay_entry.pack(fill=tk.X, pady=(0, 15))
        self.delay_entry.insert(0, "5")

        # Progress bar
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(
            main_frame, variable=self.progress_var, maximum=100
        )
        self.progress_bar.pack(fill=tk.X, pady=(0, 10))

        # Status label
        self.status_label = ttk.Label(
            main_frame,
            text="Ready. Click 'Start Typing' and switch to target window.",
            font=("Helvetica", 10, "italic"),
            foreground="#333333",
            wraplength=400,
        )
        self.status_label.pack(pady=(0, 15))

        # Buttons frame
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(fill=tk.X, pady=(5, 0))

        self.start_btn = ttk.Button(
            btn_frame,
            text="▶ Start Typing",
            command=self.start_typing_thread,
        )
        self.start_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 5))

        self.stop_btn = ttk.Button(
            btn_frame,
            text="⏹ Stop",
            state=tk.DISABLED,
            command=self.stop_typing,
        )
        self.stop_btn.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(5, 0))

        # Safety Footer
        footer = ttk.Label(
            main_frame,
            text="Safety: Move mouse to any screen corner to trigger emergency fail-safe.",
            font=("Helvetica", 8, "italic"),
            foreground="gray",
            wraplength=400,
        )
        footer.pack(side=tk.BOTTOM, pady=(15, 0))

    def start_typing_thread(self):
        text = self.text_entry.get().strip()
        if not text:
            messagebox.showwarning("Input Error", "Please enter text to type.")
            return

        try:
            count = int(self.count_entry.get().strip())
            if count <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Input Error", "Repeat count must be a positive integer."
            )
            return

        try:
            countdown = int(self.delay_entry.get().strip())
            if countdown < 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning(
                "Input Error", "Countdown must be 0 or a positive integer."
            )
            return

        self.is_typing = True
        self.stop_requested = False
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)

        threading.Thread(
            target=self._typing_worker,
            args=(text, count, countdown),
            daemon=True,
        ).start()

    def stop_typing(self):
        self.stop_requested = True
        self.status_label.config(text="Stopping...", foreground="red")

    def _typing_worker(self, text, count, countdown):
        for s in range(countdown, 0, -1):
            if self.stop_requested:
                self._finish_work("Cancelled during countdown.")
                return
            self.status_label.config(
                text=f"Switch to target window! Starting in {s}s...",
                foreground="orange",
            )
            time.sleep(1)

        if self.stop_requested:
            self._finish_work("Cancelled before typing.")
            return

        self.status_label.config(text="Typing in progress...", foreground="green")

        use_clipboard = IS_MAC and any(ord(c) > 127 for c in text)
        if use_clipboard:
            try:
                import pyperclip

                pyperclip.copy(text)
            except ImportError:
                use_clipboard = False

        try:
            for i in range(1, count + 1):
                if self.stop_requested:
                    self._finish_work(f"Stopped by user ({i-1}/{count} typed).")
                    return

                if use_clipboard:
                    pyautogui.hotkey("command", "v")
                else:
                    pyautogui.typewrite(text, interval=0.005)

                time.sleep(0.05)
                pyautogui.press("enter")
                time.sleep(0.05)

                progress_percent = (i / count) * 100
                self.progress_var.set(progress_percent)
                self.status_label.config(
                    text=f"Typed {i}/{count}", foreground="green"
                )

            self._finish_work("Finished typing successfully!")
        except pyautogui.FailSafeException:
            self._finish_work("Emergency Fail-Safe triggered! (Mouse in corner)")
        except Exception as e:
            self._finish_work(f"Error: {str(e)}")

    def _finish_work(self, message):
        self.is_typing = False
        self.stop_requested = False
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.status_label.config(text=message, foreground="blue")


def launch_gui():
    root = tk.Tk()
    AutoTyperGUI(root)
    root.mainloop()


if __name__ == "__main__":
    launch_gui()
