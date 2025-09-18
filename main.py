class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average_grade(self):
        grades_list = [g for grades in self.grades.values() for g in grades]
        return round(sum(grades_list) / len(grades_list), 1) if grades_list else 0

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {self.average_grade()}\n"
                f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
                f"Завершенные курсы: {', '.join(self.finished_courses)}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        grades_list = [g for grades in self.grades.values() for g in grades]
        return round(sum(grades_list) / len(grades_list), 1) if grades_list else 0

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {self.average_grade()}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}")

def average_student_grade(students, course):
    all_grades = []
    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])
    return round(sum(all_grades) / len(all_grades), 1) if all_grades else 0

def average_lecturer_grade(lecturers, course):
    all_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])
    return round(sum(all_grades) / len(all_grades), 1) if all_grades else 0

student1 = Student('Ольга', 'Смирнова', 'Ж')
student2 = Student('Олег', 'Сидоров', 'М')
student1.courses_in_progress += ['Python', 'Git']
student2.courses_in_progress += ['Python']
student1.finished_courses += ['Введение в программирование']

lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Пётр', 'Петров')
lecturer1.courses_attached += ['Python']
lecturer2.courses_attached += ['Git']

reviewer1 = Reviewer('Сергей', 'Сергеев')
reviewer2 = Reviewer('Марина', 'Кузнецова')
reviewer1.courses_attached += ['Python']
reviewer2.courses_attached += ['Git']

reviewer1.rate_hw(student1, 'Python', 9)
reviewer1.rate_hw(student2, 'Python', 8)
reviewer2.rate_hw(student1, 'Git', 10)

student1.rate_lecture(lecturer1, 'Python', 10)
student1.rate_lecture(lecturer1, 'Python', 8)
student2.rate_lecture(lecturer1, 'Python', 7)
student1.rate_lecture(lecturer2, 'Git', 9)

print(student1, end="\n\n")
print(student2, end="\n\n")
print(lecturer1, end="\n\n")
print(lecturer2, end="\n\n")
print(reviewer1, end="\n\n")
print(reviewer2, end="\n\n")

print("Лучший студент?", student1 > student2)
print("Лучший лектор?", lecturer1 > lecturer2, end="\n\n")

print("Средняя оценка студентов по Python:", average_student_grade([student1, student2], 'Python'))
print("Средняя оценка лекторов по Python:", average_lecturer_grade([lecturer1, lecturer2], 'Python'))

