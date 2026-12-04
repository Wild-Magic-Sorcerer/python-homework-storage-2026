#!/usr/bin/env python3

import argparse

def third_side(a, b, c):
    """
    Находит третью сторону прямоугольного треугольника по двум известным сторонам.
    :param a: Первый катет.
    :param b: Второй катет.
    :param c: Гипотенуза.
    :return: Третья сторона треугольника.
    :raises ValueError: Если введённая длина сторон не положительная, если длина гипотенузы больше длины катета, если дана длина только 1 стороны.
    """
    if a <= 0 or b <= 0 or c <= 0:
        raise ValueError("Длина сторон треугольника должна быть положительной!")
    if a >= c:
        raise ValueError("Такого треугольника не существует!")
    if b:
        return (a ** 2 + b ** 2) ** 0.5
    elif c:
        return (a ** 2 - c ** 2) ** 0.5
    else:
        raise ValueError("Две стороны должны быть определены, одной недостаточно!")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(prog = "", description = "", epilog = "")
    parser.add_argument("cathetus", type = float, help = "Катет треугольника")
    parser.add_argument("-s", "--second_cathetus", type = float, default = None, help = "Второй катет треугольника")
    parser.add_argument("-h", "--hypotenuse", type = float, default = None, help = "Гипотенуза треугольника")
    args = parser.parse_args()
    final_side = third_side(args.cathetus, args.second_cathetus, args.hypotenuse)
    print(f'Длина третьей стороны треугольника {final_side}')
