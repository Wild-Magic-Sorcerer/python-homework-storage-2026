import argparse
import re
import sys

DATE_PATTERN = r"^\d{4}-\d{2}-\d{2}$"
LINE_DATE_PATTERN = r"\b{}\b"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Поиск строк в лог-файле по дате")

    parser.add_argument("input", help="Входной лог-файл для чтения")
    parser.add_argument("date", help="Дата в формате YYYY-MM-DD")
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Файл для сохранения результата, если не указан — вывод в терминал"
    )

    args = parser.parse_args()

    if not re.match(DATE_PATTERN, args.date):
        print(f"Ошибка: дата '{args.date}' должна быть в формате YYYY-MM-DD", file=sys.stderr)
        sys.exit(2)

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Ошибка: файл {args.input} не найден", file=sys.stderr)
        sys.exit(2)
    except OSError as e:
        print(f"Ошибка чтения файла: {e}", file=sys.stderr)
        sys.exit(2)

    pattern = re.compile(LINE_DATE_PATTERN.format(re.escape(args.date)))

    found = []
    for line in lines:
        if pattern.search(line):
            found.append(line.rstrip("\n"))

    if args.output is not None:
        try:
            with open(args.output, "w", encoding="utf-8") as f:
                for line in found:
                    f.write(line + "\n")
        except OSError as e:
            print(f"Ошибка записи в файл: {e}", file=sys.stderr)
            sys.exit(2)
    else:
        for line in found:
            print(line)

    print(f"Найдено строк: {len(found)}")