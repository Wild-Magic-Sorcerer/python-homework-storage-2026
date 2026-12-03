#!/usr/bin/env python3

SUBJECTS = ("Математика", "Физика", "Программирование", "История", "Ботаника")

def get_valid_mark(subject_name: str) -> int:
    while True:
        try:
            val = int(input(f"Оценка по предмету '{subject_name}' (3-5): "))
            if 3 <= val <= 5:
                return val
            print("Ошибка: оценка должна быть от 3 до 5.")
        except ValueError:
            print("Ошибка: введите целое число!")

if __name__ == '__main__':
    student_data = {}

    while True:
        student_name = input("Введите имя студента (или 'STOP' для завершения): ")

        if student_name.lower() == 'STOP':
            break
        if not student_name.strip():
            print("Имя не может быть пустым!")
            continue
        marks_list = []
        for subject in SUBJECTS:
            marks_list.append(get_valid_mark(subject))
        student_data[student_name] = marks_list

    if not student_data:
        print("Список студентов пуст.")
    else:
        all_marks = []
        for marks in student_data.values():
            all_marks.extend(marks)

        print(f"\nСредний балл: {sum(all_marks) / len(all_marks):.2f}")
        print(f"Минимальная оценка: {min(all_marks)}")
        print(f"Максимальная оценка: {max(all_marks)}")
