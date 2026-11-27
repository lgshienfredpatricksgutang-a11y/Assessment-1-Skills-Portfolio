# Assessment-1 Skills-Portfolio

## Programming Skills Portfolio

This repository contains my solutions for the CodeLab II assessment. It includes three Tkinter GUI applications:

1. Maths Quiz (`01-MathsQuiz.py`)
2. Alexa Tell Me a Joke (`02-AlexaJoke.py`)
3. Student Manager (`03-StudentManager.py`)

## Requirements

- Python 3.8 or newer
- Tkinter (included with the standard Python installer; no extra packages needed)

## How to run

Make sure the text files (`randomJokes.txt` and `studentMarks.txt`) are in the **same folder** as the Python scripts.

Open any script in an IDE such as VS Code and run it, or use a terminal:


python 01-MathsQuiz.py
python 02-AlexaJoke.py
python 03-StudentManager.py


Exercise summaries

 1. Maths Quiz
- Choose a difficulty: Easy (1 digit), Moderate (2 digits) or Advanced (4 digits).
- 10 random addition/subtraction questions, with two attempts for each.
- 10 points for a correct first try, 5 points for a correct second try.
- Shows the final score out of 100 with a grade (A+ for over 90), then lets you play again.
- Rejects non-numeric answers with a message instead of crashing.

2. Alexa Tell Me a Joke
- Loads jokes from `randomJokes.txt` and shows a random setup.
- Buttons: **Alexa tell me a Joke**, **Show Punchline**, **Next Joke** and **Quit**.
- Shows an error message if the joke file is missing.

3. Student Manager
- Loads student marks from `studentMarks.txt`.
- **1. View all records:** name, number, total coursework, exam mark, percentage and grade for every student, then the class size and average percentage.
- **2. View one student:** type a student's name or number and click the button.
- **3. Highest total** and **4. Lowest total:** shows the top and bottom student.
- Skips badly formatted lines, and shows a message if `studentMarks.txt` is missing.
- The optional extension (sort, add, delete, update) is not included.

Files in this repository

FilePurpose 

| `01-MathsQuiz.py` | Exercise 1 |
| `02-AlexaJoke.py` | Exercise 2 |
| `03-StudentManager.py` | Exercise 3 |
| `randomJokes.txt` | Joke data for Exercise 2 |
| `studentMarks.txt` | Student data for Exercise 3 |

Notes on sources and AI

Where AI tools or online resources helped, this is acknowledged in the comments at the top of each Python file and next to the relevant code.
