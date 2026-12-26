import tkinter as tk
from tkinter import messagebox
from logic import calculate_student_grade

# --- Color Settings (Light Theme) ---
BG_COLOR = "#f0f0f0"  # Light gray background
TEXT_COLOR = "#000000"  # Black text
ENTRY_BG = "#ffffff"  # White input boxes


def on_calculate_click():
  try:
    name = entry_name.get()
    code = entry_code.get()
    physics = float(entry_physics.get())
    math = float(entry_math.get())
    english = float(entry_english.get())
    computer = float(entry_computer.get())

    result = calculate_student_grade(physics, math, english, computer)

    if result["error"] is not None:
      messagebox.showerror("Error", result["error"])
      return

    result_text = (
        f"Student: {name} (Code: {code})\n"
        f"Final Degree: {result['final_degree']} / {result['max_degree']}\n"
        f"Percentage: {result['percentage']}%\n"
        f"Grade: {result['grade']}"
    )
    label_result.config(text=result_text, fg="#0052cc", bg=BG_COLOR)

  except ValueError:
    messagebox.showerror(
        "Input Error", "Please enter valid numeric values for all degrees!"
    )


def on_clear_click():
  entry_name.delete(0, tk.END)
  entry_code.delete(0, tk.END)
  entry_physics.delete(0, tk.END)
  entry_math.delete(0, tk.END)
  entry_english.delete(0, tk.END)
  entry_computer.delete(0, tk.END)
  label_result.config(text="")


# --- Main Window Setup ---
root = tk.Tk()
root.title("Student Grade Calculator")
root.geometry("400x480")
root.resizable(False, False)
root.config(bg=BG_COLOR)  # Force light background for the window

# --- Header Title ---
tk.Label(
    root,
    text="Student Grade Calculator",
    font=("Arial", 16, "bold"),
    pady=10,
    bg=BG_COLOR,
    fg=TEXT_COLOR,
).pack()

# --- Input Fields & Labels ---
tk.Label(root, text="Student Name:", bg=BG_COLOR, fg=TEXT_COLOR).pack()
entry_name = tk.Entry(root, width=30, bg=ENTRY_BG, fg=TEXT_COLOR)
entry_name.pack(pady=2)

tk.Label(root, text="Student Code:", bg=BG_COLOR, fg=TEXT_COLOR).pack()
entry_code = tk.Entry(root, width=30, bg=ENTRY_BG, fg=TEXT_COLOR)
entry_code.pack(pady=2)

tk.Label(
    root, text="Physics Degree (out of 100):", bg=BG_COLOR, fg=TEXT_COLOR
).pack()
entry_physics = tk.Entry(root, width=30, bg=ENTRY_BG, fg=TEXT_COLOR)
entry_physics.pack(pady=2)

tk.Label(
    root, text="Math Degree (out of 100):", bg=BG_COLOR, fg=TEXT_COLOR
).pack()
entry_math = tk.Entry(root, width=30, bg=ENTRY_BG, fg=TEXT_COLOR)
entry_math.pack(pady=2)

tk.Label(
    root, text="English Degree (out of 100):", bg=BG_COLOR, fg=TEXT_COLOR
).pack()
entry_english = tk.Entry(root, width=30, bg=ENTRY_BG, fg=TEXT_COLOR)
entry_english.pack(pady=2)

tk.Label(
    root, text="Computer Degree (out of 100):", bg=BG_COLOR, fg=TEXT_COLOR
).pack()
entry_computer = tk.Entry(root, width=30, bg=ENTRY_BG, fg=TEXT_COLOR)
entry_computer.pack(pady=2)

# --- Buttons Frame ---
btn_frame = tk.Frame(root, bg=BG_COLOR)
btn_frame.pack(pady=15)

tk.Button(
    btn_frame,
    text="Calculate",
    command=on_calculate_click,
    bg="#4CAF50",
    fg="white",
    font=("Arial", 11, "bold"),
    width=12,
).pack(side=tk.LEFT, padx=5)

tk.Button(
    btn_frame,
    text="Clear",
    command=on_clear_click,
    bg="#f44336",
    fg="white",
    font=("Arial", 11, "bold"),
    width=10,
).pack(side=tk.LEFT, padx=5)

# --- Result Display Label ---
label_result = tk.Label(
    root, text="", font=("Arial", 11, "bold"), justify="center", bg=BG_COLOR
)
label_result.pack(pady=10)

root.mainloop()