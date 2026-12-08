# Student Gradebook (Python / OOP)

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Notebook-Jupyter-F37626?logo=jupyter&logoColor=white)
![Paradigm](https://img.shields.io/badge/Paradigm-OOP-8E44AD)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A console **Student Gradebook** written in Python using **Object-Oriented Programming**. It keeps students and their grades in a dictionary and offers a menu to add students, record grades, calculate averages, print report cards, and find the highest grade.

> 🎓 Project for **CIT-249: Special Topics** (Python / Data Science)

---

## ✨ Features

| Menu option | What it does |
|---|---|
| 1. Add Student | Adds a new student (warns if they already exist) |
| 2. Add Grade | Records or updates a grade (0–100) for an assignment; asks you to add the student first if they're unknown |
| 3. Calculate Average | Shows a student's average grade |
| 4. Generate Report Card | Lists all of a student's grades and their average |
| 5. Find Highest Grade | Shows the highest grade across every student and assignment |
| 6. Exit | Quits the program |

- Input validation: grades must be numbers between 0 and 100
- Clear feedback and error messages for invalid input or unknown students
- Organised as a single `StudentGradebook` class with one method per task

---

## 🧠 How It Works

Data is stored in a nested dictionary — each student name maps to a dictionary of `assignment: grade`:

```python
gradebook = {
    "Mohammed": {"CIT-249 MAJOR": 95.0},
    "Ahmed":    {"CIT-249 MAJOR": 65.0},
}
```

The `StudentGradebook` class holds the data and the methods `add_student`, `add_grade`, `calculate_average`, `generate_report_card` and `highest_grade`. A `main()` function runs the menu loop.

---

## 🚀 Run It

**As a script**

```bash
python student_gradebook.py
```

**As a notebook**

Open `Student_Gradebook.ipynb` in Jupyter and run the cell.

Requires only Python 3 — no external libraries.

---

## 💻 Example

```
Student Gradebook Menu:
1. Add Student
2. Add Grade
3. Calculate Average
4. Generate Report Card
5. Find Highest Grade
6. Exit
Enter your choice: 1
Enter student name: Mohammed
Student 'Mohammed' has been added.

Enter your choice: 2
Enter student name: Mohammed
Enter assignment name: CIT-249 MAJOR
Enter grade (0-100): 95
Grade for 'CIT-249 MAJOR' added/updated for 'Mohammed'.

Enter your choice: 4
Enter student name: Mohammed

Report Card for Mohammed:
  CIT-249 MAJOR: 95.0
  Average Grade: 95.00
```

| Menu | Exit |
|:---:|:---:|
| <img src="docs/images/01-menu.png" width="360"> | <img src="docs/images/02-exit.png" width="360"> |

---

## 📂 Project Structure

```
.
├── student_gradebook.py                      # The program as a runnable script
├── Student_Gradebook.ipynb                   # The same program as a Jupyter notebook
├── docs/
│   ├── CIT-249 Student Gradebook Report.docx # Project report
│   ├── Student Gradebook Presentation.pptx   # Slides
│   └── images/                               # Console screenshots
├── LICENSE
└── README.md
```

The student names, IDs and instructor name were removed from the report and the slides (and from their document properties). The names "Mohammed" and "Ahmed" that appear in the code are sample test data, not real people. Nothing else was changed.

---

## 🔮 Possible Improvements

- Save the gradebook to a file or database so data isn't lost on exit
- A graphical interface
- Class-wide statistics and student comparisons
- Deleting students or grades

---

## 📚 Course Information

| | |
|---|---|
| **Course** | CIT-249: Special Topics |
| **Project** | Student Gradebook in Python (OOP) |
| **Author** | [Gakbo](https://github.com/Gakbo) and team |

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
