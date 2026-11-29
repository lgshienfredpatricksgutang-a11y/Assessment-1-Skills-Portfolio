"""
01-MathsQuiz.py - Exercise 1: Maths Quiz (Tkinter)
10 random add/subtract questions at 3 difficulty levels.
10 points for a correct first try, 5 points for a correct second try.
Shows the score out of 100 and a grade at the end, then offers a replay.
"""

# AI Reference: Used GPT (Prompt: "check if my exercises fulfil the requirements") for parameterizing randomInt and disabling Submit during pauses.

import tkinter as tk
import random
from PIL import Image, ImageTk, ImageSequence

FONT_NAME = "Comic Sans MS"
BACKGROUND_FILE = "cat-cat-math.gif"
LOGO_FILE = "il_fullxfull.168587617.jpg"
CAT_ICON_FILE = "cat_icon.png"

class MathsQuiz:
    QUESTIONS_PER_QUIZ = 10

    def __init__(self, root):
        self.root = root
        self.root.title("Maths Quiz")
        self.root.geometry("400x300")
        self.root.eval('tk::PlaceWindow . center')

        self.bg_photo, self.frame_index = None, 0
        self.current_width, self.current_height = 400, 300
        self.score, self.question_count, self.current_answer, self.attempts, self.difficulty = 0, 0, 0, 0, 1

        # Load Assets
        try: self.frames = [f.copy() for f in ImageSequence.Iterator(Image.open(BACKGROUND_FILE))]
        except Exception as e: print(f"BG Error: {e}"); self.frames = []
        
        try: self.logo_photo = ImageTk.PhotoImage(Image.open(LOGO_FILE).resize((100, 100)))
        except Exception: self.logo_photo = None

        try: self.cat_icon = ImageTk.PhotoImage(Image.open(CAT_ICON_FILE).resize((30, 30)))
        except Exception: self.cat_icon = None

        self.root.bind('<Configure>', self.on_resize)
        self.animate_gif()

        # Setup Frames
        self.menu_frame, self.quiz_frame, self.result_frame = tk.Frame(root), tk.Frame(root), tk.Frame(root)
        for f in (self.menu_frame, self.quiz_frame, self.result_frame): f.grid(row=0, column=0, sticky='nsew')
        
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self.setup_quiz()
        self.setup_result()
        self.displayMenu()

    # --- Helper Methods for shorter code ---
    def add_bg(self, frame):
        """Creates a background label and pushes it to the back."""
        bg = tk.Label(frame)
        bg.place(x=0, y=0, relwidth=1, relheight=1)
        bg.lower()
        return bg

    def set_grid(self, frame, rows):
        """Applies grid weights to center content."""
        frame.grid_columnconfigure(0, weight=1)
        for r, w in rows.items(): frame.grid_rowconfigure(r, weight=w)

    def make_btn(self, parent, text, cmd, width=25):
        """Creates a cat-themed button."""
        return tk.Button(parent, text=text, image=self.cat_icon, compound=tk.LEFT if self.cat_icon else tk.NONE,
                         font=(FONT_NAME, 14, 'bold'), bg="#FAD6A5", fg="#5C4033", activebackground="#E8B07D",
                         relief="flat", width=width, command=cmd)

    # --- Animation & Resizing ---
    def animate_gif(self):
        if self.frames:
            self.bg_photo = ImageTk.PhotoImage(self.frames[self.frame_index].resize((self.current_width, self.current_height)))
            for attr in ['menu_bg', 'quiz_bg', 'result_bg']:
                if hasattr(self, attr): getattr(self, attr).config(image=self.bg_photo)
            self.frame_index = (self.frame_index + 1) % len(self.frames)
        self.root.after(50, self.animate_gif)

    def on_resize(self, event):
        if event.widget == self.root and event.width > 50 and event.height > 50:
            self.current_width, self.current_height = event.width, event.height

    # --- Main Logic (Required Functions) ---
    def displayMenu(self):
        for w in self.menu_frame.winfo_children(): w.destroy()
        self.menu_bg = self.add_bg(self.menu_frame)
        self.set_grid(self.menu_frame, {0:1, 1:0, 2:0, 3:0, 4:0, 5:0, 6:1})

        if self.logo_photo: tk.Label(self.menu_frame, image=self.logo_photo, bg="white").grid(row=1, column=0, pady=5)
        tk.Label(self.menu_frame, text='DIFFICULTY LEVEL', bg="white", fg="#5C4033", font=(FONT_NAME, 20, 'bold')).grid(row=2, column=0, pady=10)
        
        for i, txt in enumerate(["1. Easy (1 digit)", "2. Moderate (2 digits)", "3. Advanced (4 digits)"]):
            self.make_btn(self.menu_frame, txt, lambda lvl=i+1: self.start_quiz(lvl)).grid(row=3+i, column=0, pady=5)
        self.menu_frame.tkraise()

    def start_quiz(self, diff):
        self.difficulty, self.score, self.question_count = diff, 0, 0
        self.next_question()

    def randomInt(self, diff):
        if diff == 1: return random.randint(1, 9)
        elif diff == 2: return random.randint(10, 99)
        return random.randint(1000, 9999)

    def decideOperation(self): 
        return random.choice(['+', '-'])

    def setup_quiz(self):
        self.quiz_bg = self.add_bg(self.quiz_frame)
        self.set_grid(self.quiz_frame, {0:1, 1:0, 2:0, 3:0, 4:0, 5:1})

        self.q_label = tk.Label(self.quiz_frame, text='', font=(FONT_NAME, 28, 'bold'), bg="white", fg="#5C4033")
        self.q_label.grid(row=1, column=0, pady=20)
        
        self.ans_entry = tk.Entry(self.quiz_frame, font=(FONT_NAME, 20), justify="center", width=10)
        self.ans_entry.grid(row=2, column=0, pady=10, ipady=5)
        self.ans_entry.bind('<Return>', lambda e: self.isCorrect())

        self.submit_btn = self.make_btn(self.quiz_frame, "Submit", self.isCorrect, width=12)
        self.submit_btn.grid(row=3, column=0, pady=10)
        self.feedback_label = tk.Label(self.quiz_frame, text='', fg='red', font=(FONT_NAME, 16, 'bold'))

    def displayProblem(self):
        self.feedback_label.grid_remove()
        n1, n2, op = self.randomInt(self.difficulty), self.randomInt(self.difficulty), self.decideOperation()
        self.current_answer = n1 + n2 if op == '+' else n1 - n2
        self.q_label.config(text=f'{n1} {op} {n2} =')
        
        self.ans_entry.delete(0, tk.END)
        self.ans_entry.focus_set()
        self.submit_btn.config(state=tk.NORMAL)
        self.attempts = 1

    def next_question(self):
        if self.question_count >= self.QUESTIONS_PER_QUIZ: 
            self.displayResults()
        else:
            self.question_count += 1
            self.quiz_frame.tkraise()
            self.displayProblem()

    def isCorrect(self):
        if self.submit_btn['state'] == tk.DISABLED: return
        
        try: ans = int(self.ans_entry.get())
        except ValueError:
            self.feedback_label.config(text='Please enter a valid number!', fg='red')
            self.feedback_label.grid(row=4, column=0, pady=10)
            return

        if ans == self.current_answer:
            self.score += 10 if self.attempts == 1 else 5
            msg = 'Correct! 10 points.' if self.attempts == 1 else 'Correct on 2nd try! 5 points.'
            self.feedback_label.config(text=msg, fg='green')
            self.submit_btn.config(state=tk.DISABLED)
            self.root.after(1000, self.next_question)
        else:
            if self.attempts == 1:
                self.attempts = 2
                self.feedback_label.config(text='Wrong! Try again.', fg='red')
                self.ans_entry.delete(0, tk.END)
            else:
                self.feedback_label.config(text=f'Wrong! The answer was {self.current_answer}.', fg='red')
                self.submit_btn.config(state=tk.DISABLED)
                self.root.after(1500, self.next_question)
        self.feedback_label.grid(row=4, column=0, pady=10)

    def setup_result(self):
        self.result_bg = self.add_bg(self.result_frame)
        self.set_grid(self.result_frame, {0:1, 1:0, 2:0, 3:0, 4:1})

        self.result_label = tk.Label(self.result_frame, text='', font=(FONT_NAME, 24), bg="white", fg="#5C4033")
        self.result_label.grid(row=1, column=0, pady=20)
        
        self.rank_label = tk.Label(self.result_frame, text='', font=(FONT_NAME, 20, 'bold'), bg="white", fg="#5C4033")
        self.rank_label.grid(row=2, column=0, pady=10)
        
        self.make_btn(self.result_frame, "Play Again", self.displayMenu, width=15).grid(row=3, column=0, pady=20)

    def displayResults(self):
        self.result_frame.tkraise()
        self.result_label.config(text=f"Quiz is Over!\nYour Score: {self.score}/100")
        
        rank = 'A+' if self.score >= 90 else 'A' if self.score >= 80 else 'B' if self.score >= 70 else 'C' if self.score >= 60 else 'D' if self.score >= 50 else 'F'
        self.rank_label.config(text=f'Rank: {rank}')

if __name__ == '__main__':
    root = tk.Tk()
    app = MathsQuiz(root)
    root.mainloop()