#після рефакторингу
class CourseConfig:
    def __init__(self, max_it_score, max_lab_score, lab_count, auto_exam_threshold):
        self.max_it_score = max_it_score
        self.max_lab_score = max_lab_score
        self.lab_count = lab_count
        self.auto_exam_threshold = auto_exam_threshold


class StudentPerformance:
    def __init__(self, name, course_config: CourseConfig):
        self.name = name
        self.course_config = course_config

        self.lab_scores = [0] * course_config.lab_count
        self.lab_attempts = [0] * course_config.lab_count

        self.it_score = 0
        self.it_attempts = 0

    def submit_lab(self, lab_index, attempts, score):
        if not self._is_valid_lab_index(lab_index):
            return

        self.lab_attempts[lab_index] = attempts
        self.lab_scores[lab_index] = self._limit_score(score, self.course_config.max_lab_score)

    def submit_it_project(self, attempts, score):
        self.it_attempts = attempts
        self.it_score = self._limit_score(score, self.course_config.max_it_score)

    def calculate_total_score(self):
        return sum(self.lab_scores) + self.it_score

    def calculate_max_score(self):
        return (self.course_config.lab_count * self.course_config.max_lab_score +
                self.course_config.max_it_score)

    def has_auto_exam(self):
        total = self.calculate_total_score()
        threshold = self.calculate_max_score() * self.course_config.auto_exam_threshold
        return total >= threshold

    def _limit_score(self, score, max_score):
        return min(score, max_score)

    def _is_valid_lab_index(self, index):
        return 0 <= index < self.course_config.lab_count


def input_course_config():
    print("=== Введення налаштувань курсу ===")
    return CourseConfig(
        max_it_score=int(input("Максимум балів за ІТЗ: ")),
        max_lab_score=int(input("Максимум балів за одну лабораторну: ")),
        lab_count=int(input("Кількість лабораторних робіт: ")),
        auto_exam_threshold=float(input("Частка для автомата (наприклад, 0.75): "))
    )


def input_student_data(student: StudentPerformance):
    print("\n=== Введення даних по лабораторних ===")
    for i in range(student.course_config.lab_count):
        print(f"\nЛабораторна {i + 1}:")
        attempts = int(input("  Кількість спроб: "))
        score = int(input("  Бал за останню спробу: "))
        student.submit_lab(i, attempts, score)

    print("\n=== Введення даних по ІТЗ ===")
    attempts = int(input("Кількість спроб: "))
    score = int(input("Бал за останню спробу: "))
    student.submit_it_project(attempts, score)


def print_result(student: StudentPerformance):
    total = student.calculate_total_score()
    is_auto = student.has_auto_exam()

    print(f"\nСтудент: {student.name}")
    print(f"Загальна кількість балів: {total}")
    print("Отримано автомат за курс 🟢" if is_auto else "Не отримано автомат за курс 🔴")


def main():
    course_config = input_course_config()
    name = input("\nВведіть ім'я студента: ")

    student = StudentPerformance(name, course_config)

    input_student_data(student)
    print_result(student)


if __name__ == "__main__":
    main()
