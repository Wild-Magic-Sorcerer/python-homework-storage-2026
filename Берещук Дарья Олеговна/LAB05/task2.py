import argparse
import sys

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Калькулятор с историей")

    parser.add_argument("x", type=float, help="Первое число X")
    parser.add_argument("y", type=float, help="Второе число Y")

    parser.add_argument(
        "--operation", "-op",
        choices=["add", "sub", "mul", "div"],
        default=None,
        help="Операция: add, sub, mul, div (если не указана — просто вывести числа)"
    )

    parser.add_argument(
        "--rounding", "-r",
        type=int,
        default=2,
        help="Количество знаков после запятой (по умолчанию 2)"
    )

    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Файл для сохранения результата, если не указан, не сохраняет результат"
    )

    args = parser.parse_args()

    if args.rounding < 0:
        print("Ошибка: количество цифр не может быть отрицательным", file=sys.stderr)
        sys.exit(2)

    if args.operation is None:
        print(f"x = {args.x}")
        print(f"y = {args.y}")
        sys.exit(0)

    if args.operation == "add":
        result = args.x + args.y
    elif args.operation == "sub":
        result = args.x - args.y
    elif args.operation == "mul":
        result = args.x * args.y
    elif args.operation == "div":
        if args.y == 0:
            print("Ошибка: деление на ноль невозможно", file=sys.stderr)
            sys.exit(2)
        result = args.x / args.y

    formatted = f"{result:.{args.rounding}f}"
    print(formatted)

    if args.output is not None:
        try:
            with open(args.output, "a", encoding="utf-8") as f:
                f.write(f"{args.x} {args.operation} {args.y} = {formatted}\n")
        except OSError as e:
            print(f"Ошибка записи в файл: {e}", file=sys.stderr)
            sys.exit(2)


