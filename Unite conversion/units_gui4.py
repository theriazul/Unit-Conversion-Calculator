import os
import subprocess
import tkinter as tk
from tkinter import font, messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
EXE_PATH = os.path.join(BASE_DIR, "units.exe")


def run_converter(event=None):
    raw_text = entry.get().strip()

    if not raw_text:
        result_label.config(text="Please enter a conversion first", fg="#e74c3c")
        return

    if not os.path.exists(EXE_PATH):
        result_label.config(text="Error: units.exe not found in this folder", fg="#e74c3c")
        messagebox.showerror(
            "Missing File",
            "units.exe was not found.\n\nKeep units_gui4.py and units.exe in the same folder."
        )
        return

    text = raw_text
    if not text.endswith("\n"):
        text += "\n"

    try:
        process = subprocess.Popen(
            [EXE_PATH],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            cwd=BASE_DIR,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)
        )

        output, error = process.communicate(text)
    except FileNotFoundError:
        result_label.config(text="Error: units.exe not found", fg="#e74c3c")
        return
    except Exception as e:
        result_label.config(text=f"Error: {e}", fg="#e74c3c")
        return

    cleaned_output = (output or "").strip()
    cleaned_error = (error or "").strip()

    if cleaned_error:
        result_label.config(text=f"Error: {cleaned_error}", fg="#e74c3c")
        return

    if not cleaned_output or cleaned_output.lower() == "error":
        result_label.config(text="Invalid conversion input", fg="#e74c3c")
        return

    result_label.config(text=cleaned_output, fg="#2ecc71")
    history_list.insert(0, f"{raw_text} → {cleaned_output}")


def clear_all():
    entry.delete(0, tk.END)
    result_label.config(text="", fg="#2ecc71")


# Main window
window = tk.Tk()
window.title("Unit Conversion")
window.geometry("560x500")
window.configure(bg="#f2f2f2")
window.resizable(False, False)

# Fonts
title_font = font.Font(family="Helvetica", size=18, weight="bold")
label_font = font.Font(family="Helvetica", size=12)
entry_font = font.Font(family="Helvetica", size=12)
result_font = font.Font(family="Helvetica", size=16, weight="bold")
history_font = font.Font(family="Helvetica", size=11)
small_font = font.Font(family="Helvetica", size=10)

# Title
title_label = tk.Label(window, text="Unit Conversion Calculator", font=title_font, bg="#f2f2f2")
title_label.pack(pady=(20, 10))

# Card frame
shadow_frame = tk.Frame(window, bg="#d0d0d0")
shadow_frame.pack(padx=20, pady=10, fill=tk.X)
card_frame = tk.Frame(shadow_frame, bg="white", bd=0)
card_frame.pack(padx=2, pady=2, fill=tk.X)

# Input row
input_frame = tk.Frame(card_frame, bg="white")
input_frame.pack(pady=15, padx=15)
entry_label = tk.Label(input_frame, text="Enter conversion:", font=label_font, bg="white")
entry_label.pack(side=tk.LEFT, padx=(0, 10))
entry = tk.Entry(input_frame, width=28, font=entry_font, bd=2, relief="groove")
entry.pack(side=tk.LEFT)
entry.bind("<Return>", run_converter)

# Buttons
button_frame = tk.Frame(card_frame, bg="white")
button_frame.pack(pady=(0, 12))

convert_button = tk.Button(
    button_frame,
    text="Convert",
    font=label_font,
    bg="#3498db",
    fg="white",
    activebackground="#2980b9",
    activeforeground="white",
    padx=20,
    pady=6,
    bd=0,
    relief="ridge",
    command=run_converter,
)
convert_button.pack(side=tk.LEFT, padx=5)

clear_button = tk.Button(
    button_frame,
    text="Clear",
    font=label_font,
    bg="#95a5a6",
    fg="white",
    activebackground="#7f8c8d",
    activeforeground="white",
    padx=20,
    pady=6,
    bd=0,
    relief="ridge",
    command=clear_all,
)
clear_button.pack(side=tk.LEFT, padx=5)

# Result label
result_label = tk.Label(card_frame, text="", font=result_font, bg="white")
result_label.pack(pady=(0, 10))

# Info text
info_label = tk.Label(
    card_frame,
    text="Use format: number source_unit target_unit",
    font=small_font,
    bg="white",
    fg="#7f8c8d"
)
info_label.pack(pady=(0, 12))

# History section
history_frame = tk.Frame(window, bg="#d0d0d0")
history_frame.pack(padx=20, pady=(0, 20), fill=tk.BOTH, expand=True)
history_card = tk.Frame(history_frame, bg="white", bd=0)
history_card.pack(padx=2, pady=2, fill=tk.BOTH, expand=True)
history_title = tk.Label(history_card, text="Conversion History", font=label_font, bg="white")
history_title.pack(pady=(10, 0))
history_list = tk.Listbox(history_card, font=history_font, height=8, bd=0, bg="white", fg="#34495e")
history_list.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# Footer instructions
footer_label = tk.Label(
    window,
    text="Examples: 10 m cm | 500 cm m | 5 kg lb | 32 c f",
    font=label_font,
    bg="#f2f2f2",
    fg="#7f8c8d",
)
footer_label.pack(side=tk.BOTTOM, pady=10)

entry.focus_set()
window.mainloop()
