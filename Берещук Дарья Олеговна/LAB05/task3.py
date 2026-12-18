import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="обработка списка строк")

    parser.add_argument(
        "strings",
        nargs="+",
        help="строки для обработки (>=1)"
    )

    parser.add_argument(
        "--count", "-с",
        action="store_true",
        help="посчитать"
    )

    parser.add_argument(
        "--unique", "-u",
        action="store_true",
        help="oставить только уникальные строки"
    )

    parser.add_argument(
        "--min-length", "-ml",
        type=int,
        default=None,
        help="вывести только строки длиной не меньше указанной"
    )

    parser.add_argument(
        "--sort",
        choices=["asc", "desc", "none"],
        default="none",
        help="cортировка: asc, desc или none (по умолчанию none)"
    )

    args = parser.parse_args()

    if args.min_length is not None and args.min_length < 0:
        parser.error("--min-length не может быть отрицательным")

    result = args.strings
    if args.min_length is not None:
        result = [s for s in result if len(s) >= args.min_length]
    if args.unique:
        result = list(set(result))

    if args.sort == "asc":
        result = sorted(result)
    elif args.sort == "desc":
        result = sorted(result, reverse=True)

    if args.count:
        print(len(result))
    else:
        for s in result:
            print(s)

