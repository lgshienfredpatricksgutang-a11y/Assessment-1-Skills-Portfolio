# Assessment-1 Skills-Portfolio

## Programming Skills Portfolio

This repository contains my solutions for the CodeLab II assessment. It includes three Tkinter GUI applications:

1. Maths Quiz (`01-MathsQuiz.py`)
2. Alexa Tell Me a Joke (`02-AlexaJoke.py`)
3. Student Manager (`03-StudentManager.py`)

## Requirements

- Python 3.8 or newer
- Tkinter (included with the standard Python installer)
- Pillow (for images and the animated GIF in the Maths Quiz)


## How to run

Make sure the text files (`randomJokes.txt` and `studentMarks.txt`) and the image assets are in the **same folder** as the Python scripts.

Open any script in an IDE such as VS Code and run it, or use a terminal:


## Exercise summaries

### 1. Maths Quiz

- Choose a difficulty: Easy (1 digit), Moderate (2 digits) or Advanced (4 digits).
- 10 random addition/subtraction questions, with two attempts for each.
- 10 points for a correct first try, 5 points for a correct second try.
- Shows the final score out of 100 with a grade (A+ for 90+), then lets you play again.
- Rejects non-numeric answers with a message instead of crashing.
- Cat theme: animated GIF background, logo on the menu, and cat icons on the buttons.
- Uses three Frames + `tkraise()` so everything stays in one window.
- Enter key submits the answer; Submit is disabled during the pause between questions.

### 2. Alexa Tell Me a Joke

- Loads jokes from `randomJokes.txt` and shows a random setup.
- Buttons: TELL ME A JOKE (GYATT), REVEAL PUNCHLINE, NEXT JOKE (RIZZ) and QUIT.
- Punchline and Next buttons stay disabled until a joke has been shown.
- Shows an error message if the joke file is missing.
- “Brainrot” theme (hot pink, neon green, Comic Sans) with playful button labels.
- Uses `pathlib` so the joke file is found next to the script no matter where it is run from.

### 3. Student Manager

- Loads student marks from `studentMarks.txt`.
- 1. View all records: name, number, total coursework, exam mark, percentage and grade for every student, then the class size and average percentage.
- 2. View one student: type a student's name or number and click the button.
- 3. Highest total and 4. Lowest total: shows the top and bottom student.
- Skips badly formatted lines, and shows a message if `studentMarks.txt` is missing.
- Professional dark-navy theme with BSU RAK Campus logo.
- Results are shown in a single Text box with a scrollbar.
- The optional extension (sort, add, delete, update) is not included.

## Files in this repository

| File | Purpose |
|------|---------|
| `01-MathsQuiz.py` | Exercise 1 |
| `02-AlexaJoke.py` | Exercise 2 |
| `03-StudentManager.py` | Exercise 3 |
| `randomJokes.txt` | Joke data for Exercise 2 |
| `studentMarks.txt` | Student data for Exercise 3 |
| `cat-cat-math.gif` | Animated background for Exercise 1 |
| `il_fullxfull.168587617.jpg` | Logo for Exercise 1 |
| `cat_icon.png` | Button icon for Exercise 1 |
| `bsu-logo-website-rebrand-2026.png` | BSU logo for Exercise 3 |

## Notes on sources and AI

Where AI tools or online resources helped, this is acknowledged in the comments at the top of each Python file.

- Exercise 1: GPT – parameterizing `randomInt` and disabling Submit during pauses.
- Exercise 2: GPT – `root.destroy` for Quit, `make_button` helper and colour constants.
