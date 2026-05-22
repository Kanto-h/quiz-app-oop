from gui import TestApp
from questions import QuestionFactory


def create_initial_data():
    demo_list = []

    data_q1 = {"text": "Столиця Франції?", "correct_answer": "Париж", "difficulty": 1}
    demo_list.append(QuestionFactory.create_question("text", data_q1))

    data_q2 = {"text": "Скільки біт у байті?", "options": ["4", "8", "16"], "correct_idx": 2, "difficulty": 1}
    demo_list.append(QuestionFactory.create_question("one_choice", data_q2))

    data_q3 = {"text": "Розташуйте розміри від найменшого:", "items": ["Кілобайт", "Байт", "Мегабайт"],
               "correct_order": [1, 0, 2], "difficulty": 2}
    demo_list.append(QuestionFactory.create_question("order", data_q3))

    return demo_list


if __name__ == "__main__":
    app = TestApp()

    app.question_database = create_initial_data()

    app.mainloop()