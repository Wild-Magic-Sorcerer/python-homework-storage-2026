#!/usr/bin/env python3
import math

def request_positive_number(message: str) -> float:
    """
    Запрашивает у пользователя положительное число.

    Args:
        message (str): Текст приглашения для ввода.

    Returns:
        float: Положительное число, введённое пользователем.

    Exceptions:
        ValueError: Если введённое значение не является числом.
    """
    while True:
        try:
            num = float(input(message))
            if num > 0:
                return num
            print("Где вы видели отрицательный отрезок? Введите положительное число.")
        except ValueError:
            print("Ошибка ввода. Введите число.")

def find_hypotenuse() -> float:
    """
    Вычисляет гипотенузу прямоугольного треугольника по двум катетам.

    Args:
        None

    Returns:
        float: Длина гипотенузы.

    Exceptions:
        None
    """
    side1 = request_positive_number("Длина первого катета: ")
    side2 = request_positive_number("Длина второго катета: ")
    return math.sqrt(side1 ** 2 + side2 ** 2)

def find_leg() -> float:
    """
    Вычисляет катет прямоугольного треугольника по гипотенузе и известному катету.

    Args:
        None

    Returns:
        float: Длина искомого катета или None, если гипотенуза не длиннее катета.

    Exceptions:
        None
    """
    hypotenuse = request_positive_number("Длина гипотенузы: ")
    leg = request_positive_number("Длина известного катета: ")
    if hypotenuse <= leg:
        print("Ошибка: гипотенуза должна быть длиннее катета!")
        return None
    return math.sqrt(hypotenuse ** 2 - leg ** 2)

if __name__ == '__main__':
    print("1. Найти гипотенузу (по двум катетам)")
    print("2. Найти катет (по гипотенузе и катету)")

    user_choice = input("Выберите действие (1 или 2): ").strip()

    if user_choice == '1':
        result = find_hypotenuse()
        print(f"Гипотенуза равна: {result:.2f}")
    elif user_choice == '2':
        result = find_leg()
        if result is not None:
            print(f"Искомый катет равен: {result:.2f}")
    else:
        print("Неверный выбор.")
