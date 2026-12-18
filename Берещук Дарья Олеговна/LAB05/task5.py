import argparse
import random
import string
import sys

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Генератор паролей")

    parser.add_argument(
        "length",
        type=int,
        help="Длина пароля (от 8 до 64)"
    )

    parser.add_argument(
        "--count", "-c",
        type=int,
        default=1,
        help="Количество паролей для генерации (по умолчанию 1)"
    )

    parser.add_argument(
        "--no-digits",
        action="store_true",
        help="Исключить цифры из пароля"
    )

    parser.add_argument(
        "--no-symbols",
        action="store_true",
        help="Исключить специальные символы из пароля"
    )

    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Файл для сохранения сгенерированных паролей"
    )

    args = parser.parse_args()

    if args.length < 8 or args.length > 64:
        print("Ошибка: длина пароля должна быть от 8 до 64", file=sys.stderr)
        sys.exit(2)

    if args.count < 1:
        print("Ошибка: количество паролей должно быть не меньше 1", file=sys.stderr)
        sys.exit(2)

    alphabet = string.ascii_letters + string.digits + string.punctuation

    if args.no_digits:
        alphabet = alphabet.replace(string.digits, "")

    if args.no_symbols:
        alphabet = alphabet.replace(string.punctuation, "")

    if not alphabet:
        print("Ошибка: после исключения символов генерация пароля невозможна", file=sys.stderr)
        sys.exit(2)

    passwords = []
    for _ in range(args.count):
        password = "".join(random.choices(alphabet, k=args.length))
        passwords.append(password)
        print(password)

    if args.output is not None:
        try:
            with open(args.output, "w", encoding="utf-8") as f:
                for password in passwords:
                    f.write(password + "\n")
        except OSError as e:
            print(f"Ошибка записи в файл: {e}", file=sys.stderr)
            sys.exit(2)