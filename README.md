# Quiz App (OOP)

A desktop testing application in Python with a CustomTkinter interface, built step by step for an object-oriented programming course.
Each stage of the course is marked with a tag from `v1.0` to `v4.0`.

## Features

- Two roles: an admin who creates and deletes questions, and a student who takes tests.
- Five question types: text answer, single choice, multiple choice, ordering, matching.
- Two test modes: training (the correct answer is shown after a mistake) and exam (results only at the end).
- Score statistics at the end of a test.

## Structure

| File | Contents |
|---|---|
| `questions.py` | `Question` base class, five subclasses, `QuestionFactory` |
| `tests.py` | `TrainingStrategy` and `ExamStrategy` (Strategy pattern), test session and statistics |
| `admin.py` | `User`, `Admin`, `Student` |
| `gui.py` | interface: login, admin panel, test and results screens |
| `main.py` | entry point with demo questions |

OOP concepts used: inheritance, polymorphism (`check_answer` in each question type), encapsulation, and the Factory and Strategy design patterns.

## Run

```
pip install customtkinter
python main.py
```
