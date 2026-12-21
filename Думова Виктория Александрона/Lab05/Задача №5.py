#!/usr/bin/env python3

import argparse
import random
import string

MIN_LENGTH = 8
MAX_LENGTH = 64
MIN_COUNT = 1
EXIT_INVALID = 2
DIGITS = string.digits
SPECIAL = "!@#$%^&*()-_=+"
LETTERS = string.ascii_letters
OUTPUT_SEPARATOR = "\n"


def build_alphabet(no_digits, no_special):
    """Формирует набор символов для генерации паролей.

    Args:
        no_digits: Если True - исключить цифры из набора.
        no_special: Если True - исключить специальные символы из набора.

    Returns:
        str: Строка, содержащая все допустимые символы.
    """
    alphabet = LETTERS
    if not no_digits:
        alphabet += DIGITS
    if not no_special:
        alphabet += SPECIAL
    return alphabet


parser = argparse.ArgumentParser(description="Генератор паролей")
parser.add_argument("length", type=int, help=f"Длина пароля {MIN_LENGTH}-{MAX_LENGTH}")
parser.add_argument("count", type=int, help="Количество паролей")
parser.add_argument("--no-digits", action="store_true", help="Исключить цифры")
parser.add_argument("--no-special", action="store_true", help="Исключить специальные символы")
parser.add_argument("--output", help="Файл для сохранения паролей")
args = parser.parse_args()

if not (MIN_LENGTH <= args.length <= MAX_LENGTH):
    parser.error(f"длина пароля должна быть от {MIN_LENGTH} до {MAX_LENGTH}")

if args.count < MIN_COUNT:
    parser.error("количество паролей должно быть положительным")

alphabet = build_alphabet(args.no_digits, args.no_special)
if not alphabet:
    parser.error("после исключения символов генерация невозможна")

passwords = ["".join(random.choice(alphabet) for _ in range(args.length))
             for _ in range(args.count)]

for password in passwords:
    print(password)

if args.output:
    with open(args.output, "w", encoding="utf-8") as file:
        for password in passwords:
            file.write(password + OUTPUT_SEPARATOR)
