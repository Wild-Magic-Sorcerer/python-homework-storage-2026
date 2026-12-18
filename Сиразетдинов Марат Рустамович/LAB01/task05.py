import math


def find_hypotenuse(a, b):
    return math.sqrt(a ** 2 + b ** 2)


def find_leg(c, a):
    if c <= a:
        raise ValueError("Ошибка: гипотенуза должна быть строго больше катета.")
    return math.sqrt(c ** 2 - a ** 2)


if __name__ == "__main__":

    choice = input("Выберите режим 1 — Гипотенузу по 2 катетам, 2 — Катет по гипотенузе и катету: ").strip()

    try:
        if choice == "1":
            a = float(input("Введите первый катет: "))
            b = float(input("Введите второй катет: "))
            if a <= 0 or b <= 0:
                raise ValueError("Ошибка: длины сторон должны быть положительными числами.")
            c = find_hypotenuse(a, b)
            print(f"Гипотенуза равна: {c}")

        elif choice == "2":
            c = float(input("Введите гипотенузу: "))
            a = float(input("Введите известный катет: "))
            if c <= 0 or a <= 0:
                raise ValueError("Ошибка: длины сторон должны быть положительными числами.")
            b = find_leg(c, a)
            print(f"Неизвестный катет равен: {b}")

        else:
            print("Неверный выбор режима.")

    except ValueError as error:
        print(error)
