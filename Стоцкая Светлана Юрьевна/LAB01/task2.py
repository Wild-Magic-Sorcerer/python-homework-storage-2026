#!/usr/bin/env python3

COURSES = ("Иностранный язык", "Высшая математика", "Органическая химия",
           "Ботаника высших растений", "Физическая культура", "Философия")
MAXIMUM = 5
MINIMUM = 3

def sort_marks(students_list, marks_list):
    max_mark = MINIMUM
    min_mark = MAXIMUM
    avg_mark = 0
    for student in range(len(students_list)):
        if len(marks_list[student]) != len(COURSES):
            print("Вы ввели оценки студента не по всем предметам!")
            break
        for subject in range(len(COURSES)):
            try:
                temp_mark = int(marks_list[student][subject])
                if not (MINIMUM <= temp_mark <= MAXIMUM):
                    raise ValueError("Оценки не могут быть слишком маленькими или слишком большими значениями!")
                avg_mark += temp_mark
                if temp_mark > max_mark:
                    max_mark = temp_mark
                if temp_mark < min_mark:
                    min_mark = temp_mark
            except ValueError:
                print("Вы ввели не число или не оценку! ")
                break

        avg_mark /= len(COURSES)
        print(f"Студент {students_list[student]}", f"Максимальная оценка {max_mark}",
              f"Минимальная оценка {min_mark}", f"Средняя оценка {avg_mark}")
        avg_mark = 0
        max_mark = MINIMUM
        min_mark = MAXIMUM

if __name__ == '__main__':
    students = []
    all_marks = []
    while True:
        name = input("Введите ФИО студента ")
        if name == "":
            break
        your_marks = input("Введите оценки студента за все курсы через пробел ")
        if name in students:
            print(f"Вы уже вводили оценки студента '{name}' ранее.")
            continue
        students.append(name)
        all_marks.append(tuple(your_marks.split()))
    print(all_marks)
    sort_marks(students, all_marks)
