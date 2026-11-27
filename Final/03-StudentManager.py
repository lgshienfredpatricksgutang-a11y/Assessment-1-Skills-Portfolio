"""
03-StudentManager.py - Exercise 3: Student Manager (Tkinter)
Menu items:  1 View all records 2 View one student (dropdown)
             3 Highest total  4 Lowest total
Extension:   5 Sort   6 Add   7 Delete   8 Update  (saved to studentMarks.txt)
File format: first line = number of students, then one line per student:
code,name,mark1,mark2,mark3,exam     e.g. 8439,Jake Hobbs,10,11,10,43
Marks are 3 coursework marks (out of 20 each) + exam (out of 100) = 160 in total.
studentMarks.txt must be in the same folder as this file.
"""

# AI / sources acknowledgement
# AI tool used: GPT.
# Prompt: "here are my exercises can you check if they fulfill the requirements at-least minimum ""
# AI-assisted parts:
# find_student and total_mark helpers; make_button helper
# add_student: input checks; delete_student and update_student: name or number, confirmation and update sub-menu

import tkinter as tk
from tkinter import messagebox, simpledialog
from collections import namedtuple
from pathlib import Path

# Each student is a namedtuple, so we can write s.exam instead of s[3].
# The 3 coursework marks are kept separately so saving never loses them.
Student = namedtuple("Student", ["number", "name", "marks", "exam"])


class StudentRecordManager:
    DATA_FILE_NAME = "studentMarks.txt"
    TOTAL_AVAILABLE = 160  # 3 x 20 coursework + 100 exam

    def __init__(self, master):
        self.master = master
        self.master.title("Student Manager")
        self.master.geometry("1000x800")
        self.master.resizable(False, False)
        self.master.configure(bg="#1B365D")

        self.frame_color = "#005A9C"
        self.text_color = "#60C1E5"

        # The data file is found next to this script
        self.txt_file = Path(__file__).resolve().parent / self.DATA_FILE_NAME

        try:
            self.create_initial_file()
        except OSError as error:
            messagebox.showerror(
                "File error",
                f"Could not create/read:\n{self.txt_file}\n\n{error}"
            )
            raise

        self.setup_ui()

    #Data (reading and saving the file)
    def create_initial_file(self):
        if self.txt_file.exists() and self.txt_file.stat().st_size > 0:
            return
        default_records = [
            "10",
            "1345,John Curry,8,15,7,45",
            "2345,Sam Sturtivant,14,15,14,77",
            "9876,Lee Scott,17,11,16,99",
            "3724,Matt Thompson,19,11,15,81",
            "1212,Ron Herrema,14,17,18,66",
            "8439,Jake Hobbs,10,11,10,43",
            "2344,Jo Hyde,6,15,10,55",
            "9384,Gareth Southgate,5,6,8,33",
            "8327,Alan Shearer,20,20,20,100",
            "2983,Les Ferdinand,15,17,18,92",
        ]
        self.txt_file.write_text("\n".join(default_records) + "\n", encoding="utf-8")
        # ^ create_initial_file: Creates a default data file only if there is none (or it is empty).

    def calculate_grade(self, work, test):
        total = work + test
        rating = (total / self.TOTAL_AVAILABLE) * 100
        if rating >= 70:
            grade = "A"
        elif rating >= 60:
            grade = "B"
        elif rating >= 50:
            grade = "C"
        elif rating >= 40:
            grade = "D"
        else:
            grade = "F"
        return rating, grade
        # ^ calculate_grade: Return (percentage, grade) - A 70+, B 60+, C 50+, D 40+, otherwise F.

    def total_mark(self, student):
        return sum(student.marks) + student.exam
        # ^ total_mark: Total marks out of 160.

    def read_students(self):
        students = []
        with self.txt_file.open("r", encoding="utf-8") as file:
            lines = file.readlines()

        # Skip the first line (the student count)
        if lines and len(lines[0].strip().split(',')) == 1:
            lines = lines[1:]

        for line in lines:
            line = line.strip()
            if not line:
                continue
            fields = [f.strip() for f in line.split(",")]
            if len(fields) != 6:
                continue  # skip badly formatted lines instead of crashing
            try:
                marks = tuple(int(m) for m in fields[2:5])
                exam = int(fields[5])
            except ValueError:
                continue  # skip lines where a mark is not a number
            students.append(Student(fields[0], fields[1], marks, exam))
        return students
        # ^ read_students: Read the file and return a list of Student records.

    def save_students(self, students):
        with self.txt_file.open("w", encoding="utf-8") as file:
            file.write(f"{len(students)}\n")
            for s in students:
                m1, m2, m3 = s.marks
                file.write(f"{s.number},{s.name},{m1},{m2},{m3},{s.exam}\n")
        # ^ save_students: Write all students back to the file (used by add, delete and update).

    def find_student(self, students, query):
        query = query.strip().lower()
        for i, s in enumerate(students):
            if s.name.lower() == query or s.number == query:
                return i
        return None
        # ^ find_student: Return the position of the student matching a name OR number, else None.

    # Screen layout
    def setup_ui(self):
        tk.Label(
            self.master, text="The Student Manager", bg="#1B365D",
            fg=self.text_color, font=("Impact", 60)
        ).place(x=160, y=50)

        # Saved as an attribute
        self.choose_frame = tk.Frame(self.master, bg=self.frame_color)
        self.choose_frame.place(x=50, y=150, width=900, height=600)

        tk.Label(
            self.choose_frame, text="Select a student to view information",
            fg=self.text_color, bg=self.frame_color, font=("Roboto", 20)
        ).place(x=250, y=10)

        self.create_buttons(self.choose_frame)
        self.create_text_display(self.choose_frame)
        self.refresh_dropdown()
        # ^ setup_ui: Build the title, main panel, buttons, dropdown and text box.

    def make_button(self, parent, text, command, font_size, x, y, width, height):
        tk.Button(
            parent, text=text, fg=self.text_color, bg="#1B365D",
            font=("Roboto", font_size), command=command
        ).place(x=x, y=y, width=width, height=height)
        # ^ make_button: Make one button in the app's colours.

    def create_buttons(self, parent):
        self.make_button(parent, "View All\nStudent Records", self.view_all_records, 18, 60, 60, 250, 80)
        self.make_button(parent, "Show Student High Score", self.show_highest_score, 16, 330, 60, 250, 80)
        self.make_button(parent, "Show Student Low Score", self.show_lowest_score, 16, 600, 60, 250, 80)

        tk.Label(
            parent, text="Show Individual Student Record:",
            fg=self.text_color, bg=self.frame_color, font=("Roboto", 12)
        ).place(x=60, y=150)

        self.make_button(parent, "Sort Records", self.sort_records, 12, 60, 220, 160, 35)
        self.make_button(parent, "Add Student", self.add_student, 12, 240, 220, 160, 35)
        self.make_button(parent, "Delete Student", self.delete_student, 12, 420, 220, 160, 35)
        self.make_button(parent, "Update Student", self.update_student, 12, 600, 220, 160, 35)
        # ^ create_buttons: Menu buttons (items 1, 3, 4) and extension buttons (items 5-8).

    def refresh_dropdown(self):
        if hasattr(self, 'dropdown_container'):
            self.dropdown_container.destroy()

        self.dropdown_container = tk.Frame(self.choose_frame, bg=self.frame_color)
        self.dropdown_container.place(x=60, y=175, width=350, height=35)

        names = [s.name for s in self.read_students()]
        if not names:
            names = ["(no records)"]

        self.s_select = tk.StringVar(value=names[0])
        # command= runs when a name is picked and shows that student's record
        dropdown = tk.OptionMenu(
            self.dropdown_container, self.s_select, *names,
            command=self.display_individual_record
        )
        dropdown.config(bg="#1B365D", fg=self.text_color, font=("Roboto", 12))
        dropdown.pack(fill="both", expand=True)
        # ^ refresh_dropdown: Rebuild the student dropdown so it matches the file (menu item 2).

    def create_text_display(self, parent):
        self.showcase = tk.Text(parent, font=("Roboto", 14), wrap="word")
        self.showcase.place(x=60, y=280, width=780, height=280)

        scroll = tk.Scrollbar(parent, orient="vertical", command=self.showcase.yview)
        scroll.place(x=840, y=280, height=280)
        self.showcase.config(yscrollcommand=scroll.set)
        # ^ create_text_display: Scrollable text box where all results are shown.

    #Menu items 1-4
    def _record_text(self, s, separator=True):
        work = sum(s.marks)
        rating, grade = self.calculate_grade(work, s.exam)
        text = (
            f"Name: {s.name}\n"
            f"Number: {s.number}\n"
            f"Total Coursework Score: {work}\n"
            f"Exam Score: {s.exam}\n"
            f"Overall Percentage: {rating:.2f}%\n"
            f"Grade: {grade}\n"
        )
        if separator:
            text += "\n~~~~~~~~~~~~~~~~~~~~\n\n"
        return text
        # ^ _record_text: Format one student as text. Every view uses this so the output matches.

    def view_all_records(self):
        self.showcase.delete("1.0", tk.END)
        students = self.read_students()

        if not students:
            self.showcase.insert(tk.END, "No valid student records found.\n")
            return

        for s in students:
            self.showcase.insert(tk.END, self._record_text(s))

        avg = sum(self.total_mark(s) / self.TOTAL_AVAILABLE * 100 for s in students) / len(students)
        self.showcase.insert(
            tk.END,
            f"Number of students: {len(students)}\nAverage percentage: {avg:.2f}%\n"
        )
        # ^ view_all_records: Menu 1: show every student, then the class size and average percentage.

    def display_individual_record(self, student_name):
        self.showcase.delete("1.0", tk.END)
        for s in self.read_students():
            if s.name == student_name.strip():
                self.showcase.insert(tk.END, self._record_text(s, separator=False))
                return
        self.showcase.insert(tk.END, f"No record found for {student_name}.\n")
        # ^ display_individual_record: Menu 2: show the student chosen in the dropdown.

    def show_highest_score(self):
        students = self.read_students()
        if not students:
            return
        best = max(students, key=self.total_mark)
        self.showcase.delete("1.0", tk.END)
        self.showcase.insert(tk.END, "HIGHEST SCORE\n\n" + self._record_text(best, separator=False))
        # ^ show_highest_score: Menu 3: student with the highest total (max with total_mark as the key).

    def show_lowest_score(self):
        students = self.read_students()
        if not students:
            return
        worst = min(students, key=self.total_mark)
        self.showcase.delete("1.0", tk.END)
        self.showcase.insert(tk.END, "LOWEST SCORE\n\n" + self._record_text(worst, separator=False))
        # ^ show_lowest_score: Menu 4: student with the lowest total (min with total_mark as the key).

    #Extension: menu items 5-8
    def sort_records(self):
        descending = messagebox.askyesno(
            "Sort Records", "Sort highest to lowest?\n\nYes = descending\nNo = ascending")
        students = sorted(self.read_students(), key=self.total_mark, reverse=descending)

        order = "Highest to Lowest" if descending else "Lowest to Highest"
        self.showcase.delete("1.0", tk.END)
        self.showcase.insert(tk.END, f"SORTED RECORDS ({order})\n\n")
        for s in students:
            self.showcase.insert(tk.END, self._record_text(s))
        # ^ sort_records: Menu 5: sort by total mark, ascending or descending (user chooses).

    def add_student(self):
        students = self.read_students()

        # minvalue/maxvalue make the dialog reject numbers outside the range
        number = simpledialog.askinteger(
            "Add Student", "Enter 4-digit Student Number (1000-9999):",
            minvalue=1000, maxvalue=9999)
        if number is None:
            return
        if self.find_student(students, str(number)) is not None:
            messagebox.showerror("Error", "That student number already exists.")
            return

        name = simpledialog.askstring("Add Student", "Enter Name:")
        if not name or not name.strip():
            return
        name = name.strip()
        if "," in name:
            messagebox.showerror("Error", "Names cannot contain commas (the file uses them as separators).")
            return

        marks = []
        for i in range(1, 4):
            mark = simpledialog.askinteger(
                "Add Student", f"Enter coursework mark {i} (0-20):", minvalue=0, maxvalue=20)
            if mark is None:
                return
            marks.append(mark)

        exam = simpledialog.askinteger(
            "Add Student", "Enter Exam Mark (0-100):", minvalue=0, maxvalue=100)
        if exam is None:
            return

        students.append(Student(str(number), name, tuple(marks), exam))
        self.save_students(students)
        self.refresh_dropdown()
        messagebox.showinfo("Success", "Student Added!")
        self.view_all_records()
        # ^ add_student: Menu 6: add a student after checking every value.

    def delete_student(self):
        query = simpledialog.askstring("Delete Student", "Enter the student's name or number:")
        if not query:
            return

        students = self.read_students()
        index = self.find_student(students, query)
        if index is None:
            messagebox.showerror("Error", "Student not found.")
            return

        # Ask first, because deleting changes the file
        if not messagebox.askyesno("Confirm", f"Delete {students[index].name}?"):
            return

        removed = students.pop(index)
        self.save_students(students)
        self.refresh_dropdown()
        messagebox.showinfo("Success", f"Deleted {removed.name}.")
        self.view_all_records()
        # ^ delete_student: Menu 7: delete a student found by name or number.

    def update_student(self):
        query = simpledialog.askstring("Update Student", "Enter the student's name or number:")
        if not query:
            return

        students = self.read_students()
        index = self.find_student(students, query)
        if index is None:
            messagebox.showerror("Error", "Student not found.")
            return
        s = students[index]

        choice = simpledialog.askinteger(
            "Update Student",
            f"Updating {s.name}. What would you like to change?\n"
            f"1. Name\n"
            f"2. Coursework mark 1 (now {s.marks[0]})\n"
            f"3. Coursework mark 2 (now {s.marks[1]})\n"
            f"4. Coursework mark 3 (now {s.marks[2]})\n"
            f"5. Exam mark (now {s.exam})",
            minvalue=1, maxvalue=5)
        if choice is None:
            return

        if choice == 1:
            new_name = simpledialog.askstring("Update Student", "Enter the new name:")
            if not new_name or not new_name.strip() or "," in new_name:
                return
            students[index] = s._replace(name=new_name.strip())
        elif choice in (2, 3, 4):
            new_mark = simpledialog.askinteger(
                "Update Student", "Enter the new mark (0-20):", minvalue=0, maxvalue=20)
            if new_mark is None:
                return
            marks = list(s.marks)
            marks[choice - 2] = new_mark   # choices 2, 3, 4 -> positions 0, 1, 2
            students[index] = s._replace(marks=tuple(marks))
        else:
            new_exam = simpledialog.askinteger(
                "Update Student", "Enter the new exam mark (0-100):", minvalue=0, maxvalue=100)
            if new_exam is None:
                return
            students[index] = s._replace(exam=new_exam)

        self.save_students(students)
        self.refresh_dropdown()
        messagebox.showinfo("Success", "Student updated!")
        self.view_all_records()
        # ^ update_student: Menu 8: pick a student, then pick which item to change.


def main():
    root = tk.Tk()
    StudentRecordManager(root)
    root.mainloop()


if __name__ == "__main__":
    main()
