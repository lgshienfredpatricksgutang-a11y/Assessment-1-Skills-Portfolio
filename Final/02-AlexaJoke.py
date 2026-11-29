"""
02-AlexaJoke.py - Exercise 2: "Alexa tell me a Joke" (Tkinter)
Loads jokes from randomJokes.txt (setup and punchline split at the first '?').
"Alexa tell me a Joke" / "Next Joke" show a random setup.
"Show Punchline" reveals the punchline. "Quit" closes the app.
randomJokes.txt must be in the same folder as this file.
"""

# AI / sources acknowledgement
# AI tool used: GPT.
# Prompt: "here are my exercises can you check if they fulfill the requirements at-least minimum "
# AI-assisted parts:
# Quit button uses root.destroy instead of root.quit
# make_button helper and the colour constants (replacing repeated button styling)

import tkinter as tk
import random
from pathlib import Path


class AlexaJokeApp:
    #BRAINROT THEME COLORS
    BG = '#FF00FF'           # Hot Pink background
    FG = '#00FF00'           # Neon Green text
    BTN_TEXT = '#FFFF00'     # Yellow button text
    BTN_ACTIVE = '#800080'   # Purple button click
    FONT = 'Comic Sans MS'   # Peak brainrot font

    def __init__(self, root):
        self.root = root
        self.root.title('Brainrot Joke Machine') # Changed title
        self.root.geometry('500x350')
        self.root.config(padx=20, pady=20, bg=self.BG)

        # The joke currently on screen
        self.current_setup = ''
        self.current_punchline = ''

        self.title_label = tk.Label(root, text='🤖 ALEXA JOKE TELLER 🤖', font=(self.FONT, 20, 'bold'), bg=self.BG, fg=self.FG)
        self.title_label.pack(pady=10)

        self.alexa_btn = self.make_button(root, 'TELL ME A JOKE (GYATT)', self.tell_joke)
        self.alexa_btn.pack(pady=10)

        # wraplength makes long jokes wrap onto new lines
        self.setup_label = tk.Label(root, text='', font=(self.FONT, 14, 'bold'), wraplength=450, justify='center', bg=self.BG, fg=self.FG)
        self.setup_label.pack(pady=10)

        self.punchline_label = tk.Label(root, text='', font=(self.FONT, 14, 'italic'), wraplength=450, justify='center', bg=self.BG, fg=self.FG)
        self.punchline_label.pack(pady=10)

        # Disabled until a joke is shown, so it cannot be clicked too early
        self.punchline_btn = self.make_button(root, 'REVEAL PUNCHLINE', self.show_punchline, state=tk.DISABLED)
        self.punchline_btn.pack(pady=10)

        bottom_frame = tk.Frame(root, bg=self.BG)
        bottom_frame.pack(side=tk.BOTTOM, pady=20)

        self.next_btn = self.make_button(bottom_frame, 'NEXT JOKE (RIZZ)', self.tell_joke, state=tk.DISABLED)
        self.next_btn.pack(side=tk.LEFT, padx=10)

        #destroy() closes the window properly (quit() only stops the loop).
        self.quit_btn = self.make_button(bottom_frame, 'QUIT', self.root.destroy)
        self.quit_btn.pack(side=tk.LEFT, padx=10)

        # script, so the program works from any folder.
        jokes_path = Path(__file__).resolve().parent / 'randomJokes.txt'
        self.jokes = self.load_jokes(jokes_path)

    def make_button(self, parent, text, command, state=tk.NORMAL):
        return tk.Button(parent, text=text, font=(self.FONT, 12, 'bold'), command=command, state=state, bg=self.FG, fg=self.BTN_TEXT,
                         activebackground=self.BTN_ACTIVE, activeforeground=self.BTN_TEXT)

    def load_jokes(self, filename):
        joke_list = []
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                for line in file:
                    line = line.strip()
                    if '?' in line:
                        setup, punchline = line.split('?', 1)
                        joke_list.append((setup + '?', punchline.strip()))
        except FileNotFoundError:
            self.setup_label.config(text='Error: randomJokes.txt not found.')

        return joke_list

    def tell_joke(self):
        if not self.jokes:
            return

        self.current_setup, self.current_punchline = random.choice(self.jokes)

        self.setup_label.config(text=self.current_setup)
        self.punchline_label.config(text='')

        self.punchline_btn.config(state=tk.NORMAL)
        self.next_btn.config(state=tk.NORMAL)

    def show_punchline(self):
        self.punchline_label.config(text=self.current_punchline)
        self.punchline_btn.config(state=tk.DISABLED)


if __name__ == '__main__':
    root = tk.Tk()
    app = AlexaJokeApp(root)
    root.mainloop()