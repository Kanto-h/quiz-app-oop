class ITestStrategy:
    def process_answer(self, question, answer, stats):
        raise NotImplementedError


class TrainingStrategy(ITestStrategy):
    def process_answer(self, question, answer, stats):
        is_correct = question.check_answer(answer)
        stats.record_answer(is_correct, question.text, question.user_score)

        if is_correct:
            return True, "Правильно! Молодець."
        else:
            correct_val = question.answer_key.value
            if isinstance(correct_val, (list, set, tuple)):
                correct_val = ", ".join(map(str, correct_val))
            return False, f"Неправильно. Правильна відповідь: {correct_val}"


class ExamStrategy(ITestStrategy):
    def process_answer(self, question, answer, stats):
        is_correct = question.check_answer(answer)
        stats.record_answer(is_correct, question.text, question.user_score)
        return is_correct, "Відповідь прийнята."


class TestStatistics:
    def __init__(self):
        self.correct_answers = 0
        self.total_questions = 0
        self.total_score = 0
        self.score_log = []

    def record_answer(self, is_correct, question_text, score):
        self.total_questions += 1
        if is_correct:
            self.correct_answers += 1
        self.total_score += score
        status = "Вірно" if is_correct else "Невірно"
        self.score_log.append(f"{status} | {question_text[:30]}... (+{score} балів)")

    def get_summary(self):
        perc = (self.correct_answers / self.total_questions * 100) if self.total_questions > 0 else 0
        return f"Результат: {self.correct_answers}/{self.total_questions} ({perc:.1f}%)\nБалів: {self.total_score}"


class TestManager:
    def __init__(self, student_name, strategy):
        self.student_name = student_name
        self.question_list = []
        self.stats = TestStatistics()
        self.strategy = strategy
        self.current_index = 0

    def add_question(self, question_object):
        self.question_list.append(question_object)

    def get_current_question(self):
        if 0 <= self.current_index < len(self.question_list):
            return self.question_list[self.current_index]
        return None

    def submit_answer(self, answer):
        question = self.get_current_question()
        if not question:
            return False, "Тест завершено"

        is_ok, message = self.strategy.process_answer(question, answer, self.stats)

        self.current_index += 1  # Переходим к следующему
        return is_ok, message

    def is_finished(self):
        return self.current_index >= len(self.question_list)