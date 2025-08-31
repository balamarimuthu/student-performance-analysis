# 🏫 Student Performance Analyzer – Python Project by Bala Marimuthu

This is a beginner-friendly Python project that simulates a **student report card and leaderboard system**. It allows users to add multiple classes, enter student marks across 5 subjects, calculate totals, averages, grades, and generate a ranked leaderboard for each class.

I created this as part of my learning journey in Python and data handling. It’s a simple but functional command-line tool that shows how object-oriented programming (OOP) can be used to solve real-world problems in education.

---

## 🎯 Project Purpose

The aim of this project is to:
- Practice Python concepts like classes, functions, conditionals, loops, and dictionaries
- Simulate a school system that tracks student marks across multiple classes
- Automatically calculate grades based on average performance
- Display leaderboard and student report cards

---

## 🧱 Features

- Add any number of **classes** (like `class_10A`, `class_9B`)
- Add multiple **students per class**
- Enter subject marks with validation (0–100)
- Calculate:
  - Total marks
  - Average
  - Grade (Excellent / Good / Average / Poor / Fail)
- Show **leaderboard** (sorted by total marks)
- Export all data as a nested dictionary

---

## 📂 Project Structure

The project is organized into the following files and directories:

- **`student_analyzer.py`**: The main script to run the application.
- **`school_system.py`**: Contains the `School` and `Student` classes, which handle the core logic.
- **`requirements.txt`**: Lists the project dependencies (currently none).
- **`tests/`**: Contains the unit tests for the project.
  - **`test_student.py`**: Unit tests for the `Student` class.

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. **Run the application:**
   ```bash
   python3 student_analyzer.py
   ```
   The script will prompt you to enter the number of classes, students, and their marks.

---

## 🧪 Running Tests

To run the unit tests, execute the following command from the root directory:

```bash
python3 -m unittest discover tests
```
