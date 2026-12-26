<div align="center">

# 🎓 Student Grade Calculator

**A clean, modular desktop application built with Python & Tkinter to calculate student grades, percentages, and final evaluations.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-4CAF50?style=for-the-badge)
![Architecture](https://img.shields.io/badge/Architecture-Modular-orange?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)

<br />

<!-- Replace 'screenshot.png' with the actual name of your image file -->
<img src="screenshot.png" alt="Student Grade Calculator UI" width="420" style="border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.2);" />

</div>

---

## ✨ Key Features

- **Clean & Consistent GUI:** Built with Python's native `tkinter` library featuring a clean Light Theme so it looks sharp regardless of OS Dark Mode settings.
- **Separation of Concerns (SoC):** Core calculation and validation logic (`logic.py`) is completely decoupled from the UI layer (`GUI_Grades.py`), making the code easy to maintain and scale.
- **Smart Input Validation:**
  - Blocks non-numeric inputs and empty fields with clear error popups.
  - Prevents negative scores.
  - Enforces a maximum limit of `100` per subject and `400` total.
- **Instant Results:** Displays student name, ID code, total score, percentage, and final grade evaluation immediately.
- **One-Click Reset:** Dedicated `Clear` button to quickly wipe all fields for the next student.

---

## 📂 Project Architecture

```text
Student-Grade-Calculator/
├── logic.py          # Core business logic & validation
├── GUI_Grades.py     # Tkinter graphical user interface
├── screenshot.png    # Application preview image
└── README.md         # Project documentation