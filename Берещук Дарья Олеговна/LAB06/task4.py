import argparse
import re
import sys

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Поиск совпадений регулярного выражения в файле")

    parser.add_argument("input", help="Входной файл для чтения")
    parser.add_argument("pattern", help="Регулярное выражение для поиска")
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Файл для сохранения результата, если не указан — вывод в терминал"
    )

    args = parser.parse_args()

    try:
        pattern = re.compile(args.pattern)
    except re.error as e:
        print(f"Ошибка: некорректное регулярное выражение — {e}", file=sys.stderr)
        sys.exit(2)

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Ошибка: файл {args.input} не найден", file=sys.stderr)
        sys.exit(2)
    except OSError as e:
        print(f"Ошибка чтения файла: {e}", file=sys.stderr)
        sys.exit(2)

    found = pattern.findall(text)

    if args.output is not None:
        try:
            with open(args.output, "w", encoding="utf-8") as f:
                for match in found:
                    f.write(f"{match}\n")
        except OSError as e:
            print(f"Ошибка записи в файл: {e}", file=sys.stderr)
            sys.exit(2)
    else:
        for match in found:
            print(match)

    print(f"Найдено совпадений: {len(found)}")