import math


def find_hypotenuse(a, b):
    """
    Вычисляет длину гипотенузы прямоугольного треугольника по двум катетам.

    :param a: Длина первого катета
    :param b: Длина второго катета
    :return: Длина гипотенузы
    """
    return math.sqrt(a ** 2 + b ** 2)


def find_leg(c, a):
    """
    Вычисляет длину неизвестного катета по гипотенузе и известному катету.

    :param c: Длина гипотенузы
    :param a: Длина известного катета
    :return: Длина второго катета
    """
    if c <= a:
        raise ValueError(
            "Ошибка: гипотенуза должна быть строго больше катета."
        )
    return math.sqrt(c ** 2 - a ** 2)


if __name__ == "__main__":
    choice = input(
        "Выберите режим 1 — Гипотенузу по 2 катетам, "
        "2 — Катет по гипотенузе и катету: "
    ).strip()

    try:
        match choice:
            case "1":
                a = float(input("Введите первый катет: "))
                b = float(input("Введите второй катет: "))
                if a <= 0 or b <= 0:
                    raise ValueError(
                        "Ошибка: длины сторон должны быть положительными числами."
                    )
                c = find_hypotenuse(a, b)
                print(f"Гипотенуза равна: {c}")

            case "2":
                c = float(input("Введите гипотенузу: "))
                a = float(input("Введите известный катет: "))
                if c <= 0 or a <= 0:
                    raise ValueError(
                        "Ошибка: длины сторон должны быть положительными числами."
                    )
                b = find_leg(c, a)
                print(f"Неизвестный катет равен: {b}")

            case _:
                print("Неверный выбор режима.")

    except ValueError as error:
        print(error)
