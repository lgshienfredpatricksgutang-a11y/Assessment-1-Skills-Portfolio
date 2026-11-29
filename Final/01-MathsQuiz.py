"""
01-MathsQuiz.py - Exercise 1: Maths Quiz (Tkinter)
10 random add/subtract questions at 3 difficulty levels.
10 points for a correct first try, 5 points for a correct second try.
Shows the score out of 100 and a grade at the end, then offers a continue button or reply to play again.
"""

# AI / sources acknowledgement
# AI tool used: GTP.
# Prompt: "here are my exercises can you check if they fulfill the requirements at-least minimum"
# AI-assisted parts:
# randomInt now takes the difficulty as a parameter
# isCorrect: Submit is disabled during the pause between questions (stops double scoring)
# Enter key bound to Submit; focus set on the answer box; typo fixes


import tkinter as tk
import random


class MathsQuiz:
    QUESTIONS_PER_QUIZ = 10

    def __init__(self, root):
        self.root = root
        self.root.title("Maths Quiz")
        self.root.geometry("400x300")

        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.eval('tk::PlaceWindow . center')

        # Game state
        self.score = 0
        self.question_count = 0
        self.current_answer = 0
        self.attempts = 0        # 1 = first try, 2 = second try
        self.difficulty = 1      # 1 = easy, 2 = moderate, 3 = advanced

        # Three screens (frames) in the same place; tkraise() shows one at a time
        self.menu_frame = tk.Frame(root)
        self.quiz_frame = tk.Frame(root)
        self.result_frame = tk.Frame(root)

        for frame in (self.menu_frame, self.quiz_frame, self.result_frame):
            frame.grid(row=0, column=0, sticky='nsew')

        self.setup_quiz()
        self.setup_result()
        self.displayMenu()

    # Menu 
    def displayMenu(self):
        for widget in self.menu_frame.winfo_children():
            widget.destroy()

        tk.Label(self.menu_frame, text='DIFFICULTY LEVEL',
                 font=('Arial', 14, 'bold')).pack(pady=20)

        # lambda lets each button send its own level to start_quiz
        tk.Button(self.menu_frame, text='1. Easy (1 digit)', width=20,
                  command=lambda: self.start_quiz(1)).pack(pady=5)
        tk.Button(self.menu_frame, text='2. Moderate (2 digits)', width=20,
                  command=lambda: self.start_quiz(2)).pack(pady=5)
        tk.Button(self.menu_frame, text='3. Advanced (4 digits)', width=20,
                  command=lambda: self.start_quiz(3)).pack(pady=5)

        self.menu_frame.tkraise()
        # ^ displayMenu: Show the difficulty menu (also used by Play Again).

    def start_quiz(self, difficulty):
        self.difficulty = difficulty
        self.score = 0
        self.question_count = 0
        self.next_question()
        # ^ start_quiz: Resets the score and starts question 1.

    # Making questions
    def randomInt(self, difficulty):
        #randomInt now takes difficulty as a parameter.
        if difficulty == 1:
            return random.randint(1, 9)
        elif difficulty == 2:
            return random.randint(10, 99)
        else:
            return random.randint(1000, 9999)
        # ^ randomInt: Random number with 1, 2 or 4 digits depending on the level.

    def decideOperation(self):
        return random.choice(['+', '-'])
        # ^ decideOperation: Randomly return '+' or '-'.

    # Quiz screen
    def setup_quiz(self):
        self.q_label = tk.Label(self.quiz_frame, text='', font=('Arial', 18))
        self.q_label.pack(pady=20)

        self.ans_entry = tk.Entry(self.quiz_frame, font=('Arial', 14))
        self.ans_entry.pack(pady=10)
        self.ans_entry.bind('<Return>', lambda event: self.isCorrect())  # Enter = Submit

        self.submit_btn = tk.Button(self.quiz_frame, text='Submit', command=self.isCorrect)
        self.submit_btn.pack(pady=10)

        self.feedback_label = tk.Label(self.quiz_frame, text='', fg='red')
        self.feedback_label.pack(pady=10)
        # ^ setup_quiz: Create the question label, answer box, Submit button and feedback label.

    def displayProblem(self):
        num1 = self.randomInt(self.difficulty)
        num2 = self.randomInt(self.difficulty)
        operation = self.decideOperation()

        self.current_answer = num1 + num2 if operation == '+' else num1 - num2
        self.q_label.config(text=f'{num1} {operation} {num2} =')

        self.ans_entry.delete(0, tk.END)
        self.ans_entry.focus_set()
        self.submit_btn.config(state=tk.NORMAL)
        self.attempts = 1
        # ^ displayProblem: Make a new question, shows it and remembers the correct answer.

    def next_question(self):
        if self.question_count >= self.QUESTIONS_PER_QUIZ:
            self.displayResults()
        else:
            self.question_count += 1
            self.quiz_frame.tkraise()
            self.feedback_label.config(text='')
            self.displayProblem()
        # ^ next_question: Gooes to the next question, or to the results after question 10.

    def isCorrect(self):
        if self.submit_btn['state'] == tk.DISABLED:
            return

        # only whole numbers are accepted (negatives like -54 are fine)
        try:
            user_ans = int(self.ans_entry.get())
        except ValueError:
            self.feedback_label.config(text='Please enter a valid number!', fg='red')
            return

        if user_ans == self.current_answer:
            # 10 points on the first try, 5 on the second
            if self.attempts == 1:
                self.score += 10
                self.feedback_label.config(text='Correct! 10 points.', fg='green')
            else:
                self.score += 5
                self.feedback_label.config(text='Correct on 2nd try! 5 points.', fg='green')

            self.submit_btn.config(state=tk.DISABLED)
            self.root.after(1000, self.next_question)

        else:
            if self.attempts == 1:
                # Wrong the first time: gives you one more try
                self.attempts = 2
                self.feedback_label.config(text='Wrong! Try again.', fg='red')
                self.ans_entry.delete(0, tk.END)
            else:
                # Wrong the second time: show the answer and move on
                self.feedback_label.config(
                    text=f'Wrong! The answer was {self.current_answer}.', fg='red')
                self.submit_btn.config(state=tk.DISABLED)
                self.root.after(1500, self.next_question)
        # ^ isCorrect: Checks the answer, and updates the score and show a message.

    #Results screen 
    def setup_result(self):
        self.result_label = tk.Label(self.result_frame, text='', font=('Arial', 16))
        self.result_label.pack(pady=20)

        self.rank_label = tk.Label(self.result_frame, text='', font=('Arial', 14, 'bold'))
        self.rank_label.pack(pady=10)

        tk.Button(self.result_frame, text='Play Again',
                  command=self.displayMenu).pack(pady=20)
        # ^ setup_result: Create the score label, grade label and Play Again button.

    def displayResults(self):
        self.result_frame.tkraise()
        self.result_label.config(text=f"Quiz is Over!\nYour Score: {self.score}/100")

        if self.score >= 90:
            rank = 'A+'
        elif self.score >= 80:
            rank = 'A'
        elif self.score >= 70:
            rank = 'B'
        elif self.score >= 60:
            rank = 'C'
        elif self.score >= 50:
            rank = 'D'
        else:
            rank = 'F'

        self.rank_label.config(text=f'Rank: {rank}')
        # ^ displayResults: Show the final score out of 100 and a grade (A+ for 90 and over).


if __name__ == '__main__':
    root = tk.Tk()
    app = MathsQuiz(root)
    root.mainloop()
