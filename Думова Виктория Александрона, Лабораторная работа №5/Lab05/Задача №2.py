#!/usr/bin/env python3

import argparse

DEFAULT_PRECISION = 2
EXIT_DIV_ZERO = 2
OPERATIONS = ("add", "sub", "mul", "div")
DIV_OPERATION = "div"


def compute(x, y, op):
    """Выполняет арифметическую операцию над двумя числами.

    Args:
        x: Первый операнд.
        y: Второй операнд.
        op: Одна из операций OPERATIONS.

    Returns:
        float: Результат операции.

    Raises:
        SystemExit: Если op равен div и y равен 0 (код EXIT_DIV_ZERO).
        ValueError: Если операция неизвестна.
    """
    match op:
        case "add":
            return x + y
        case "sub":
            return x - y
        case "mul":
            return x * y
        case DIV_OPERATION:
            if y == 0:
                print("Ошибка - деление на ноль невозможно.")
                raise SystemExit(EXIT_DIV_ZERO)
            return x / y
        case _:
            raise ValueError(op)


parser = argparse.ArgumentParser(description="Калькулятор")
parser.add_argument("x", type=float, help="Первое число")
parser.add_argument("y", type=float, help="Второе число")
parser.add_argument("--operation", choices=OPERATIONS, help="Операция")
parser.add_argument("--precision", type=int, default=DEFAULT_PRECISION, help="Количество знаков после запятой")
parser.add_argument("--output", help="Файл для сохранения результата")
args = parser.parse_args()

if args.operation is None:
    print(f"x - {args.x}, y - {args.y}")
else:
    result = compute(args.x, args.y, args.operation)
    formatted = f"{result:.{args.precision}f}"
    print(f"Результат - {formatted}")
    if args.output:
        with open(args.output, "a", encoding="utf-8") as file:
            file.write(f"{args.x} {args.operation} {args.y} = {formatted}\n")
