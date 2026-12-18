import argparse


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Скрипт приветствия пользователя")
    parser.add_argument(
        "username",
        help="Имя пользователя (обязательно)"
    )

    parser.add_argument(
        "--age",
        type=int,
        choices=range(0, 121),
        default=None,
        help="Возраст (целое число от 0 до 120)"
    )

    parser.add_argument(
        "--greet",
        action="store_true",
        help="Начать приветствие со слов «Уважаемый(ая)»"
    )

    args = parser.parse_args()

    if args.greet:
        result = f"Уважаемый(ая) {args.username}"
    else:
        result = args.username

    if args.age is not None:
        result += f", ваш возраст: {args.age}"

    print(result)

