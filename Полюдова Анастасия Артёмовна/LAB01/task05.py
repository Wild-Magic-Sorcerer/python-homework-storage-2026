#!/usr/bin/env python3

import argparse

CHOICES_MN = (1, 2)


if __name__ == '__main__':
    parse = argparse.ArgumentParser(description='Нахождение третьей стороны прямоугольного треугольника')
    parse.add_argument('-m', '--mode', type=int, choices=CHOICES_MN, required=True, help='1 - найти гипотенузу, 2 - найти катет')
    parse.add_argument('-a', '--a', type=float, required=True, help='Катет a')
    parse.add_argument('-b', '--b', type=float, help='Катет b')
    parse.add_argument('-c', '--c', type=float, help='Гипотенуза c')

    args = parse.parse_args()

    match args.mode:
        case 1:
            c: float = (args.a ** 2 + args.b ** 2) ** 0.5
            print(f'Гипотенуза: {c:.2f}')

        case 2:
            b: float = (args.c ** 2 - args.a ** 2) ** 0.5
            print(f'Второй катет: {b:.2f}')
            
        case _:
            print('Неверный режим')
            
