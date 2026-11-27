"""
03-StudentManager.py - Exercise 3: Student Manager (Tkinter)

Menu items:  
1 View all student records     
2 View one student
3 Student with the highest total
4 Student with the lowest total

File format (studentMarks.txt):
first line = number of students, then one line each:
code,name,mark1,mark2,mark3,exam 

e.g. 8439,Jake Hobbs,10,11,10,43
studentMarks.txt must be in the same folder as this file.
"""

import tkinter as tk
from pathlib import Path

# The data file is found next to this script
DATA_FILE = Path(__file__).resolve().parent / "studentMarks.txt"
TOTAL_MARKS = 160  # 3 coursework marks (20 each) + exam (100)


def load_students():

    students = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            lines = file.read().splitlines()
    except FileNotFoundError:
        return students  # empty list: the screen will tell the user

    for line in lines[1:]:  # lines[0] is the number of students, so skip it
        parts = line.split(",")
        if len(parts) != 6:
            continue  # skip blank or badly formatted lines
        try:
            students.append({
                "code": parts[0].strip(),
                "name": parts[1].strip(),
                "coursework": int(parts[2]) + int(parts[3]) + int(parts[4]),
                "exam": int(parts[5]),
            })
        except ValueError:
            continue  # skip a line if a mark is not a number
    return students
    # ^ load_students: reads studentMarks.txt, adds the 3 coursework marks together.


def get_total(student):
    return student["coursework"] + student["exam"]
    # ^ get_total: coursework + exam (out of 160).


def get_grade(percent):
    if percent >= 70:
        return "A"
    elif percent >= 60:
        return "B"
    elif percent >= 50:
        return "C"
    elif percent >= 40:
        return "D"
    else:
        return "F"
    # ^ get_grade: A for 70%+, B 60-69, C 50-59, D 40-49, F under 40.


def student_text(student):
    percent = get_total(student) / TOTAL_MARKS * 100
    return (
        f"Name: {student['name']}\n"
        f"Number: {student['code']}\n"
        f"Total coursework: {student['coursework']}\n"
        f"Exam mark: {student['exam']}\n"
        f"Overall percentage: {percent:.1f}%\n"
        f"Grade: {get_grade(percent)}\n"
    )
    # ^ student_text: turns one student into the text shown on screen (used by every button).


def show(text):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)
    # ^ show: clears the text box and puts new text in it.


def view_all():
    students = load_students()
    if not students:
        show("No students found. Is studentMarks.txt in the same folder?")
        return

    text = ""
    total_percent = 0
    for student in students:
        text += student_text(student) + "\n-----------------\n\n"
        total_percent += get_total(student) / TOTAL_MARKS * 100

    average = total_percent / len(students)
    text += f"Number of students: {len(students)}\nAverage percentage: {average:.1f}%\n"
    show(text)
    # ^ view_all: menu item 1 - every student, then the class size and average percentage.


def view_one():
    search = name_entry.get().strip().lower()
    if search == "":
        show("Please type a student name or number first.")
        return

    for student in load_students():
        if student["name"].lower() == search or student["code"] == search:
            show(student_text(student))
            return
    show("Student not found.")
    # ^ view_one: menu item 2 - finds a student by name or number.


def show_highest():
    students = load_students()
    if not students:
        show("No students found. Is studentMarks.txt in the same folder?")
        return
    best = max(students, key=get_total)
    show("HIGHEST TOTAL\n\n" + student_text(best))
    # ^ show_highest: menu item 3 - max() picks the student with the biggest total.


def show_lowest():
    students = load_students()
    if not students:
        show("No students found. Is studentMarks.txt in the same folder?")
        return
    worst = min(students, key=get_total)
    show("LOWEST TOTAL\n\n" + student_text(worst))
    # ^ show_lowest: menu item 4 - min() picks the student with the smallest total.


if __name__ == "__main__":
    # ---------- Window ----------
    root = tk.Tk()
    root.title("Student Manager")
    root.geometry("650x550")

    tk.Label(root, text="Student Manager", font=("Arial", 20, "bold")).pack(pady=10)

    # Buttons for menu items 1, 3 and 4
    button_row = tk.Frame(root)
    button_row.pack()
    tk.Button(button_row, text="1. View all records", command=view_all).pack(side=tk.LEFT, padx=5)
    tk.Button(button_row, text="3. Highest total", command=show_highest).pack(side=tk.LEFT, padx=5)
    tk.Button(button_row, text="4. Lowest total", command=show_lowest).pack(side=tk.LEFT, padx=5)

    # Menu item 2: type a name or number, then click the button
    search_row = tk.Frame(root)
    search_row.pack(pady=10)
    tk.Label(search_row, text="Student name or number:").pack(side=tk.LEFT)
    name_entry = tk.Entry(search_row, width=20)
    name_entry.pack(side=tk.LEFT, padx=5)
    tk.Button(search_row, text="2. View student", command=view_one).pack(side=tk.LEFT)

    # Text box (with a scrollbar) where results are shown
    text_frame = tk.Frame(root)
    text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    scrollbar = tk.Scrollbar(text_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    output = tk.Text(text_frame, wrap="word", yscrollcommand=scrollbar.set)
    output.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.config(command=output.yview)

    root.mainloop()
