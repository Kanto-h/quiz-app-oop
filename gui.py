import customtkinter as ctk
from admin import Admin, Student
from questions import QuestionFactory
from tkinter import messagebox
from tests import TrainingStrategy

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class TestApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Система тестування ЛР №4")
        self.geometry("800x600")

        self.question_database = []
        self.current_user = None

        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True, padx=20, pady=20)

        self.show_login_screen()

    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_login_screen(self):
        self.clear_container()

        ctk.CTkLabel(self.container, text="Вхід у систему", font=("Arial", 24, "bold")).pack(pady=20)

        self.login_entry = ctk.CTkEntry(self.container, placeholder_text="Введіть логін", width=300)
        self.login_entry.pack(pady=10)

        btn_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        btn_frame.pack(pady=20)

        ctk.CTkButton(btn_frame, text="Я Адміністратор", command=self.login_as_admin).pack(side="left", padx=10)
        ctk.CTkButton(btn_frame, text="Я Студент", command=self.login_as_student).pack(side="left", padx=10)

    def login_as_admin(self):
        login = self.login_entry.get()
        admin_user = Admin(login)

        if admin_user.is_authorized():
            self.current_user = admin_user
            self.show_admin_screen()
        else:
            from tkinter import messagebox
            messagebox.showerror("Помилка", "Доступ заборонено! Тільки для 'фішер'")

    def login_as_student(self):
        login = self.login_entry.get()
        if not login:
            login = "Анонім"
        self.current_user = Student(login)
        self.show_student_mode_selection()


    def show_student_mode_selection(self):
        self.clear_container()
        ctk.CTkLabel(self.container, text=f"Вітаємо, {self.current_user.login}!", font=("Arial", 20)).pack(pady=20)
        ctk.CTkLabel(self.container, text="Оберіть режим тестування:").pack(pady=5)

        ctk.CTkButton(self.container, text="Тренування (з підказками)",
                      command=lambda: self.start_test_session("1")).pack(pady=10)
        ctk.CTkButton(self.container, text="Екзамен (суворий режим)",
                      command=lambda: self.start_test_session("2")).pack(pady=10)

        ctk.CTkButton(self.container, text="Назад", fg_color="gray", command=self.show_login_screen).pack(pady=20)


    def show_admin_screen(self):
        self.clear_container()
        ctk.CTkLabel(self.container, text="Панель Адміністратора", font=("Arial", 20, "bold")).pack(pady=10)

        self.questions_frame = ctk.CTkScrollableFrame(self.container, width=600, height=150)
        self.questions_frame.pack(pady=10)
        self.refresh_question_list()

        ctk.CTkLabel(self.container, text="--- Створення питання ---", font=("Arial", 14, "bold")).pack(pady=5)

        self.type_var = ctk.StringVar(value="Текстове")
        self.type_menu = ctk.CTkOptionMenu(self.container,
                                           values=["Текстове", "Один вибір", "Послідовність"],
                                           variable=self.type_var,
                                           command=self.update_form)
        self.type_menu.pack(pady=10)

        self.form_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        self.form_frame.pack(fill="x", padx=20)

        self.update_form("Текстове")

        self.btn_save = ctk.CTkButton(self.container, text="Зберегти питання", fg_color="green",
                                      command=self.save_question_logic)
        self.btn_save.pack(pady=10)

        ctk.CTkButton(self.container, text="Вихід", fg_color="gray", command=self.show_login_screen).pack()

    def update_form(self, choice):
        for widget in self.form_frame.winfo_children():
            widget.destroy()
        self.entry_text = ctk.CTkEntry(self.form_frame, placeholder_text="Текст питання", width=500)
        self.entry_text.pack(pady=5)

        self.entry_diff = ctk.CTkEntry(self.form_frame, placeholder_text="Складність (1-5)", width=100)
        self.entry_diff.pack(pady=5)

        match choice:
            case "Текстове":
                self.entry_correct = ctk.CTkEntry(self.form_frame, placeholder_text="Правильна відповідь", width=500)
                self.entry_correct.pack(pady=5)

            case "Один вибір":
                self.entry_options = ctk.CTkEntry(self.form_frame, placeholder_text="Варіанти через кому", width=500)
                self.entry_options.pack(pady=5)
                self.entry_correct_idx = ctk.CTkEntry(self.form_frame, placeholder_text="Номер правильної (1, 2...)",
                                                      width=500)
                self.entry_correct_idx.pack(pady=5)

            case "Послідовність":
                self.entry_items = ctk.CTkEntry(self.form_frame, placeholder_text="Елементи через кому", width=500)
                self.entry_items.pack(pady=5)
                self.entry_order = ctk.CTkEntry(self.form_frame, placeholder_text="Порядок через пробіл (1 2 3)",
                                                width=500)
                self.entry_order.pack(pady=5)

    def save_question_logic(self):
        q_type = self.type_var.get()
        text = self.entry_text.get()
        diff = self.entry_diff.get()

        success = False
        message = ""

        match q_type:
            case "Текстове":
                correct = self.entry_correct.get()
                success, message = self.current_user.create_text_question(
                    self.question_database, text, correct, diff
                )

            case "Один вибір":
                opts = self.entry_options.get().split(',')
                c_idx = self.entry_correct_idx.get()
                success, message = self.current_user.create_one_choice(
                    self.question_database, text, opts, c_idx, diff
                )

            case "Послідовність":
                items = self.entry_items.get().split(',')

                raw_order = self.entry_order.get()

                order_list = raw_order.replace(',', ' ').split()

                success, message = self.current_user.create_order(
                    self.question_database, text, items, order_list, diff
                )

            case _:
                message = "Помилка: невідомий тип питання"

        if success:
            messagebox.showinfo("Успіх", message)
            self.refresh_question_list()
            self.update_form(q_type)
        else:
            messagebox.showerror("Помилка", message)


    def refresh_question_list(self):
        for widget in self.questions_frame.winfo_children():
            widget.destroy()

        if not self.question_database:
            ctk.CTkLabel(self.questions_frame, text="База порожня").pack()
            return

        for i, q in enumerate(self.question_database, 1):
            q_text = f"{i}. {q.text[:40]}... [{q.__class__.__name__}]"
            row = ctk.CTkFrame(self.questions_frame, fg_color="transparent")
            row.pack(fill="x", pady=2)

            ctk.CTkLabel(row, text=q_text).pack(side="left", padx=5)
            ctk.CTkButton(row, text="X", width=30, fg_color="red",
                          command=lambda idx=i: self.delete_q(idx)).pack(side="right")

    def save_text_question(self):
        text = self.entry_text.get()
        correct = self.entry_correct.get()
        diff = self.entry_diff.get()

        success, message = self.current_user.create_text_question(
            self.question_database, text, correct, diff
        )

        if success:
            messagebox.showinfo("Успіх", message)
            self.entry_text.delete(0, 'end')
            self.entry_correct.delete(0, 'end')
            self.entry_diff.delete(0, 'end')
            self.refresh_question_list()
        else:
            messagebox.showerror("Помилка", message)

    def delete_q(self, index):
        success, message = self.current_user.delete_question(self.question_database, index)
        if success:
            self.refresh_question_list()
        else:   
            messagebox.showerror("Помилка", message)


    def start_test_session(self, mode_idx):
        if not self.question_database:
            messagebox.showwarning("Помилка", "У базі немає питань! Покличте адміна.")
            return

        strategy = self.current_user.get_strategy(mode_idx)

        self.test_manager, msg = self.current_user.start_test(self.question_database, strategy)

        self.show_question_screen()

    def show_question_screen(self):
        self.clear_container()

        question = self.test_manager.get_current_question()

        if not question:
            self.show_results_screen()
            return

        curr_i = self.test_manager.current_index + 1
        total_q = len(self.test_manager.question_list)
        ctk.CTkLabel(self.container, text=f"Питання {curr_i} з {total_q}", font=("Arial", 12)).pack(pady=5)

        ctk.CTkLabel(self.container, text=question.get_text(), font=("Arial", 18, "bold"), wraplength=600).pack(pady=20)

        self.answer_entry = ctk.CTkEntry(self.container, placeholder_text="Ваша відповідь тут...", width=400)
        self.answer_entry.pack(pady=10)
        self.answer_entry.bind("<Return>", lambda event: self.handle_answer())  # Щоб працював Enter

        ctk.CTkButton(self.container, text="Відповісти", command=self.handle_answer, fg_color="blue").pack(pady=20)

    def handle_answer(self):
        user_input = self.answer_entry.get()

        if not user_input.strip():
            messagebox.showwarning("Увага", "Введіть хоча б щось!")
            return

        is_ok, feedback = self.test_manager.submit_answer(user_input)

        if isinstance(self.test_manager.strategy, TrainingStrategy):
            messagebox.showinfo("Результат", feedback)

        if self.test_manager.is_finished():
            self.show_results_screen()
        else:
            self.show_question_screen()

    def show_results_screen(self):
        self.clear_container()

        ctk.CTkLabel(self.container, text="ТЕСТ ЗАВЕРШЕНО", font=("Arial", 24, "bold")).pack(pady=20)

        summary = self.test_manager.stats.get_summary()
        ctk.CTkLabel(self.container, text=summary, font=("Arial", 16)).pack(pady=10)

        ctk.CTkButton(self.container, text="До головного меню", command=self.show_login_screen).pack(pady=20)

        self.test_manager.stats.show_detailed_report()
