#!/usr/bin/env python3

SUBJECTS = ("Математика", "Физика", "Программирование", "История", "Ботаника")
MIN_MARK: int = 3
MAX_MARK: int = 5

def get_valid_mark(subject_name: str) -> int:
    """
    Запрашивает у пользователя оценку по предмету и проверяет её валидность.

    Args:
        subject_name (str): Название предмета.

    Returns:
        int: Валидная оценка в диапазоне от MIN_MARK до MAX_MARK.

    Exceptions:
        ValueError: Если введённое значение не является целым числом.
    """
    while True:
        try:
            val = int(input(f"Оценка по предмету '{subject_name}' ({MIN_MARK}-{MAX_MARK}): "))
            if MIN_MARK <= val <= MAX_MARK:
                return val
            print(f"Ошибка: оценка должна быть от {MIN_MARK} до {MAX_MARK}.")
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
