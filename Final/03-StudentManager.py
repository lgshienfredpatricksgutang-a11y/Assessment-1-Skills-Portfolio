"""
03-StudentManager.py - Exercise 3: Student Manager (Tkinter)
Menu items:  
1 View all student records     
2 View one student
3 Student with the highest total
4 Student with the lowest total
studentMarks.txt must be in the same folder as this file.
"""

import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk

# The data file is found next to this script
DATA_FILE = Path(__file__).resolve().parent / "studentMarks.txt"
TOTAL_MARKS = 160  # 3 coursework marks (20 each) + exam (100)

#PROFESSIONAL THEME COLORS
BG_COLOR = "#2C3E50"      # Dark Navy
TEXT_COLOR = "white"
BTN_COLOR = "#3498DB"     # Bright Blue
BTN_FONT = ("Segoe UI", 10, "bold")
TITLE_FONT = ("Segoe UI", 24, "bold")

def load_students():
    students = []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            lines = file.read().splitlines()
    except FileNotFoundError:
        return students

    for line in lines[1:]:  # lines[0] is the number of students
        parts = line.split(",")
        if len(parts) != 6:
            continue
        try:
            students.append({
                "code": parts[0].strip(),
                "name": parts[1].strip(),
                "coursework": int(parts[2]) + int(parts[3]) + int(parts[4]),
                "exam": int(parts[5]),
            })
        except ValueError:
            continue
    return students

def get_total(student):
    return student["coursework"] + student["exam"]

def get_grade(percent):
    if percent >= 70: return "A"
    elif percent >= 60: return "B"
    elif percent >= 50: return "C"
    elif percent >= 40: return "D"
    else: return "F"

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

def show(text):
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)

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

def show_highest():
    students = load_students()
    if not students:
        show("No students found. Is studentMarks.txt in the same folder?")
        return
    best = max(students, key=get_total)
    show("HIGHEST TOTAL\n\n" + student_text(best))

def show_lowest():
    students = load_students()
    if not students:
        show("No students found. Is studentMarks.txt in the same folder?")
        return
    worst = min(students, key=get_total)
    show("LOWEST TOTAL\n\n" + student_text(worst))


if __name__ == "__main__":
    #Window
    root = tk.Tk()
    root.title("Student Manager")
    root.geometry("700x600")
    root.configure(bg=BG_COLOR) # Apply dark navy background

    #BSU LOGO
    try:
        logo_img = Image.open("bsu-logo-website-rebrand-2026.png")
        logo_img = logo_img.resize((120, 100)) # Adjust size as needed
        logo_photo = ImageTk.PhotoImage(logo_img)
        
        # Place the logo in the top left corner
        logo_label = tk.Label(root, image=logo_photo, bg=BG_COLOR)
        logo_label.place(x=20, y=20)
        
        # Keep a reference to the image so Python doesn't garbage collect it
        root.logo_photo = logo_photo 
    except Exception as e:
        print(f"Could not load bsu_logo.png: {e}")

    # Title
    tk.Label(root, text="STUDENT MANAGER", font=TITLE_FONT, bg=BG_COLOR, fg=TEXT_COLOR).pack(pady=20)

    # Buttons for menu items 1, 3 and 4
    button_row = tk.Frame(root, bg=BG_COLOR)
    button_row.pack(pady=5)
    tk.Button(button_row, text="1. View all records", font=BTN_FONT, bg=BTN_COLOR, fg=TEXT_COLOR, command=view_all).pack(side=tk.LEFT, padx=5)
    tk.Button(button_row, text="3. Highest total", font=BTN_FONT, bg=BTN_COLOR, fg=TEXT_COLOR, command=show_highest).pack(side=tk.LEFT, padx=5)
    tk.Button(button_row, text="4. Lowest total", font=BTN_FONT, bg=BTN_COLOR, fg=TEXT_COLOR, command=show_lowest).pack(side=tk.LEFT, padx=5)

    # Menu item 2: type a name or number, then click the button
    search_row = tk.Frame(root, bg=BG_COLOR)
    search_row.pack(pady=15)
    tk.Label(search_row, text="Student Name or Number:", font=BTN_FONT, bg=BG_COLOR, fg=TEXT_COLOR).pack(side=tk.LEFT, padx=5)
    name_entry = tk.Entry(search_row, width=20, font=("Segoe UI", 12))
    name_entry.pack(side=tk.LEFT, padx=5)
    tk.Button(search_row, text="2. View student", font=BTN_FONT, bg=BTN_COLOR, fg=TEXT_COLOR, command=view_one).pack(side=tk.LEFT, padx=5)

    # Text box (with a scrollbar) where results are shown
    text_frame = tk.Frame(root)
    text_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    scrollbar = tk.Scrollbar(text_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    # Using Consolas (monospace) makes the student data align perfectly
    output = tk.Text(text_frame, wrap="word", yscrollcommand=scrollbar.set, font=("Consolas", 12), bg="white", fg="black")
    output.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar.config(command=output.yview)

    root.mainloop()