#!/usr/bin/env python3

import argparse

MIN_AGE = 0
MAX_AGE = 120
EXIT_INVALID = 2


def positive_int_0_120(value):
    """Преобразует строку в int и проверяет диапазон возраста.

    Args:
        value: Строковое представление возраста.

    Returns:
        int: Проверенный возраст в диапазоне [MIN_AGE, MAX_AGE].

    Raises:
        argparse.ArgumentTypeError: Если значение не является целым числом или вне диапазона.
    """
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"возраст {value} не является целым числом")
    if not (MIN_AGE <= number <= MAX_AGE):
        raise argparse.ArgumentTypeError(f"возраст должен быть от {MIN_AGE} до {MAX_AGE}")
    return number


parser = argparse.ArgumentParser(description="Приветствие пользователя")
parser.add_argument("name", help="Имя пользователя")
parser.add_argument("--age", type=positive_int_0_120, help=f"Возраст от {MIN_AGE} до {MAX_AGE}")
parser.add_argument("--greet", action="store_true", help="Использовать обращение Уважаемый(ая)")
args = parser.parse_args()

prefix = "Уважаемый(ая) " if args.greet else ""
if args.age is not None:
    print(f"{prefix}{args.name}, ваш возраст - {args.age}.")
else:
    print(f"{prefix}{args.name}!")
    
