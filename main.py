# Учебная группа: студенты, лекторы и проверяющие.
# Задания 1-4: наследование, взаимодействие классов,
# магические методы и полевые испытания.


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    # Задание 2: студент ставит оценку лектору за лекции.
    # Работает, только если лектор закреплён за курсом,
    # а студент этот курс изучает.
    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return "Ошибка"
        if course not in self.courses_in_progress:
            return "Ошибка"
        if course not in lecturer.courses_attached:
            return "Ошибка"
        if not 0 <= grade <= 10:
            return "Ошибка"

        lecturer.grades.setdefault(course, []).append(grade)

    # Средняя оценка за ДЗ — нужна для __str__ и сравнений (задание 3).
    @property
    def average_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    # Задание 3: вывод информации о студенте.
    def __str__(self):
        in_progress = ", ".join(self.courses_in_progress) or "Нет"
        finished = ", ".join(self.finished_courses) or "Нет"
        return (f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {self.average_grade:.1f}\n"
            f"Курсы в процессе изучения: {in_progress}\n"
            f"Завершенные курсы: {finished}")

    # Задание 3: сравнение студентов по средней оценке за ДЗ.
    def __eq__(self, other):
        return self.average_grade == other.average_grade

    def __lt__(self, other):
        return self.average_grade < other.average_grade

    def __le__(self, other):
        return self.average_grade <= other.average_grade

    def __gt__(self, other):
        return self.average_grade > other.average_grade

    def __ge__(self, other):
        return self.average_grade >= other.average_grade


# Задание 1: общий родитель для лекторов и проверяющих.
# Имя, фамилия и закреплённые курсы живут здесь.
class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


# Задание 1: лектор — наследник Mentor.
# Плюс словарь оценок за лекции (задание 2).
class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    # Средняя оценка за лекции — для __str__ и сравнений (задание 3).
    @property
    def average_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    # Задание 3: вывод информации о лекторе.
    def __str__(self):
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за лекции: {self.average_grade:.1f}"
        )

    # Задание 3: сравнение лекторов по средней оценке за лекции.
    def __eq__(self, other):
        return self.average_grade == other.average_grade

    def __lt__(self, other):
        return self.average_grade < other.average_grade

    def __le__(self, other):
        return self.average_grade <= other.average_grade

    def __gt__(self, other):
        return self.average_grade > other.average_grade

    def __ge__(self, other):
        return self.average_grade >= other.average_grade


# Задание 1: проверяющий — тоже наследник Mentor.
# Задание 2: только он умеет ставить оценки за ДЗ.
class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if not isinstance(student, Student):
            return "Ошибка"
        if course not in self.courses_attached:
            return "Ошибка"
        if course not in student.courses_in_progress:
            return "Ошибка"
        if not 0 <= grade <= 10:
            return "Ошибка"

        student.grades.setdefault(course, []).append(grade)


# Задание 4: средняя оценка за ДЗ по курсу среди списка студентов.
def average_hw_grade(students, course):
    grades = [g for s in students for g in s.grades.get(course, [])]
    return sum(grades) / len(grades) if grades else 0


# Задание 4: средняя оценка за лекции по курсу среди списка лекторов.
def average_lecture_grade(lecturers, course):
    grades = [g for l in lecturers for g in l.grades.get(course, [])]
    return sum(grades) / len(grades) if grades else 0


# Задание 4: полевые испытания.
if __name__ == "__main__":
    lecturer_1 = Lecturer("Иван", "Иванов")
    lecturer_2 = Lecturer("Сергей", "Сергеев")

    reviewer_1 = Reviewer("Пётр", "Петров")
    reviewer_2 = Reviewer("Анна", "Смирнова")

    student_1 = Student("Алёхина", "Ольга", "Ж")
    student_2 = Student("Кузнецов", "Максим", "М")

    lecturer_1.courses_attached += ["Python", "Java"]
    lecturer_2.courses_attached += ["C++", "Python"]

    reviewer_1.courses_attached += ["Python", "C++"]
    reviewer_2.courses_attached += ["Java", "Python"]

    student_1.courses_in_progress += ["Python", "Java"]
    student_2.courses_in_progress += ["C++", "Python"]

    # Студенты ставят оценки лекторам.
    student_1.rate_lecture(lecturer_1, "Python", 7)
    student_1.rate_lecture(lecturer_1, "Python", 8)
    student_1.rate_lecture(lecturer_2, "Python", 9)
    student_2.rate_lecture(lecturer_2, "Python", 10)
    student_2.rate_lecture(lecturer_1, "Java", 6)

    # Проверяющие ставят оценки за ДЗ.
    reviewer_1.rate_hw(student_1, "Python", 9)
    reviewer_1.rate_hw(student_1, "Python", 10)
    reviewer_2.rate_hw(student_1, "Java", 8)
    reviewer_1.rate_hw(student_2, "C++", 7)
    reviewer_2.rate_hw(student_2, "Python", 6)

    # Проверяем __str__ у всех классов.
    print(reviewer_1, "\n")
    print(reviewer_2, "\n")
    print(lecturer_1, "\n")
    print(lecturer_2, "\n")
    print(student_1, "\n")
    print(student_2, "\n")

    # Проверяем сравнения.
    print("student_1 > student_2:", student_1 > student_2)
    print("lecturer_1 < lecturer_2:", lecturer_1 < lecturer_2)
    print()

    # Проверяем функции подсчёта средней оценки по курсу.
    print(
        "Средняя оценка за ДЗ по Python:",
        f"{average_hw_grade([student_1, student_2], 'Python'):.1f}",
    )
    print(
        "Средняя оценка за лекции по Python:",
        f"{average_lecture_grade([lecturer_1, lecturer_2], 'Python'):.1f}",
    )