#до рефакторингу коду
class StudentPerformance:
    def __init__(self, name, course_config):
        # Ініціалізація об'єкта студента.
        self.name = name
        self.course_config = course_config

        # Списки для збереження балів та кількості спроб по лабораторних
        self.lab_scores = [0] * course_config['lab_count']    # Бали за кожну ЛР, початково 0
        self.lab_attempts = [0] * course_config['lab_count']  # Кількість спроб здачі ЛР, початково 0

        # Бали та кількість спроб за індивідуальне творче завдання (ІТЗ)
        self.it_score = 0
        self.it_attempts = 0

    def submit_lab(self, lab_index, attempts, last_score):
        # Метод для внесення даних по конкретній лабораторній роботі.
        if 0 <= lab_index < self.course_config['lab_count']:
            self.lab_attempts[lab_index] = attempts
            # Записуємо бал, але не більше максимально допустимого за ЛР
            self.lab_scores[lab_index] = min(last_score, self.course_config['max_lab_score'])

    def submit_it_project(self, attempts, last_score):
        # Метод для внесення даних по індивідуальному творчому завданню (ІТЗ).
        self.it_attempts = attempts
        # Записуємо бал, але не більше максимально допустимого за ІТЗ
        self.it_score = min(last_score, self.course_config['max_it_score'])

    def get_final_score(self):
        # Обчислює сумарний бал студента і визначає, чи вистачає його для автоматичного проходження.
        total_score = sum(self.lab_scores) + self.it_score  # Сумуємо бали за ЛР і ІТЗ
        max_possible = (self.course_config['lab_count'] * self.course_config['max_lab_score'] +
                        self.course_config['max_it_score'])  # Максимально можливий бал
        threshold = self.course_config['auto_exam_threshold'] * max_possible  # Пороговий бал для автомата
        return total_score, total_score >= threshold  # Повертаємо бал та True/False чи достатньо для автомата


def main():
    # Введення налаштувань курсу від користувача
    print("=== Введення налаштувань курсу ===")
    max_it_score = int(input("Максимум балів за ІТЗ: "))
    max_lab_score = int(input("Максимум балів за одну лабораторну: "))
    lab_count = int(input("Кількість лабораторних робіт: "))
    auto_exam_threshold = float(input("Частка для автомата (наприклад, 0.75): "))

    course_settings = {
        'max_it_score': max_it_score,
        'max_lab_score': max_lab_score,
        'lab_count': lab_count,
        'auto_exam_threshold': auto_exam_threshold
    }

    # Введення імені студента
    name = input("\nВведіть ім'я студента: ")
    student = StudentPerformance(name, course_settings)  # Створення об'єкта класу

    # Введення даних по лабораторних роботах
    print("\n=== Введення даних по лабораторних ===")
    for i in range(lab_count):
        print(f"\nЛабораторна {i + 1}:")
        attempts = int(input("  Кількість спроб: "))
        score = int(input("  Бал за останню спробу: "))
        student.submit_lab(i, attempts, score)  # Записуємо дані в об'єкт

    # Введення даних по індивідуальному творчому завданню (ІТЗ)
    print("\n=== Введення даних по ІТЗ ===")
    it_attempts = int(input("Кількість спроб: "))
    it_score = int(input("Бал за останню спробу: "))
    student.submit_it_project(it_attempts, it_score)  # Записуємо дані в об'єкт

    # Отримання фінального результату і вивід
    total, is_auto = student.get_final_score()
    print(f"\nСтудент: {student.name}")
    print(f"Загальна кількість балів: {total}")
    if is_auto:
        print("Отримано автомат за курс 🟢")
    else:
        print("Не отримано автомат за курс 🔴")


if __name__ == "__main__":
    main()
