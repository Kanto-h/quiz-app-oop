from tests import TestManager, TrainingStrategy, ExamStrategy
from questions import QuestionFactory


class User:
    def __init__(self, login):
        self.login = login

    def show_menu(self, context_data):
        raise NotImplementedError("Метод show_menu має бути реалізований")


class Admin(User):
    def __init__(self, login="admin"):
        super().__init__(login)

    def is_authorized(self):
        return self.login == "zxc"

    def delete_question(self, q_list, index):
        try:
            idx = int(index) - 1
            if 0 <= idx < len(q_list):
                removed = q_list.pop(idx)
                return True, f"Успішно видалено: {removed.text[:20]}..."
            return False, "Помилка: Невірний номер питання."
        except (ValueError, TypeError):
            return False, "Помилка: Номер має бути числом."


    def create_text_question(self, q_list, text, correct, diff):
        try:
            data = {
                "text": text,
                "correct_answer": correct,
                "difficulty": int(diff)
            }
            q = QuestionFactory.create_question("text", data)
            q_list.append(q)
            return True, "Текстове питання додано!"
        except Exception as e:
            return False, f"Помилка: {e}"

    def create_one_choice(self, q_list, text, options_list, correct_idx, diff):
        try:
            data = {
                "text": text,
                "options": [o.strip() for o in options_list],
                "correct_idx": int(correct_idx),
                "difficulty": int(diff)
            }
            q = QuestionFactory.create_question("one_choice", data)
            q_list.append(q)
            return True, "Питання з одним вибором додано!"
        except Exception as e:
            return False, f"Помилка: {e}"

    def create_multi_choice(self, q_list, text, options_list, correct_indices_list, diff):
        try:
            indices = [int(i) for i in correct_indices_list]
            data = {
                "text": text,
                "options": [o.strip() for o in options_list],
                "correct_indices": indices,
                "difficulty": int(diff)
            }
            q = QuestionFactory.create_question("multi_choice", data)
            q_list.append(q)
            return True, "Питання з декількома варіантами додано!"
        except Exception as e:
            return False, f"Помилка: {e}"

    def create_order(self, q_list, text, items_list, correct_order_list, diff):
        try:
            order = [int(i) for i in correct_order_list]
            data = {
                "text": text,
                "items": [i.strip() for i in items_list],
                "correct_order": order,
                "difficulty": int(diff)
            }
            q = QuestionFactory.create_question("order", data)
            q_list.append(q)
            return True, "Питання на послідовність додано!"
        except Exception as e:
            return False, f"Помилка: {e}"

    def create_matching(self, q_list, text, left, right, pairs_dict, diff):
        try:
            data = {
                "text": text,
                "left": left,
                "right": right,
                "pairs": pairs_dict,
                "difficulty": int(diff)
            }
            q = QuestionFactory.create_question("matching", data)
            q_list.append(q)
            return True, "Питання на відповідність додано!"
        except Exception as e:
            return False, f"Помилка: {e}"


class Student(User):
    def __init__(self, login):
        super().__init__(login)

    def get_strategy(self, mode_index):
        if mode_index == "2":
            return ExamStrategy()
        return TrainingStrategy()

    def start_test(self, question_list, strategy):
        if not question_list:
            return None, "База питань порожня!"

        manager = TestManager(self.login, strategy)
        for q in question_list:
            manager.add_question(q)

        return manager, "Тест готовий до запуску"