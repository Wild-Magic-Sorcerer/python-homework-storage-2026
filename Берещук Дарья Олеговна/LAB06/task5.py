import argparse
import re
import sys

PATTERNS = {
    "digits": r"\b\d+\b",
    "phones": r"(?:\+7\d{10}|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}|\b\d{2}-\d{2}-\d{2}\b|\b\d{6}\b)",
    "domains": r"\b[a-zA-Z0-9][a-zA-Z0-9-]*\.[a-zA-Z]{2,}\b",
    "urls": r"https?://[^\s]+",
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Поиск значений в файле по режимам")

    parser.add_argument("input", help="Входной файл для чтения")
    parser.add_argument(
        "mode",
        choices=["digits", "phones", "domains", "urls"],
        help="Режим поиска: digits, phones, domains, urls"
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Файл для сохранения результата, если не указан — вывод в терминал"
    )

    args = parser.parse_args()

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Ошибка: файл {args.input} не найден", file=sys.stderr)
        sys.exit(2)
    except OSError as e:
        print(f"Ошибка чтения файла: {e}", file=sys.stderr)
        sys.exit(2)

    pattern = re.compile(PATTERNS[args.mode])
    found = pattern.findall(text)

    result_lines = []
    for value in found:
        result_lines.append(f"{args.mode}: {value}")

    if args.output is not None:
        try:
            with open(args.output, "w", encoding="utf-8") as f:
                for line in result_lines:
                    f.write(line + "\n")
        except OSError as e:
            print(f"Ошибка записи в файл: {e}", file=sys.stderr)
            sys.exit(2)
    else:
        for line in result_lines:
            print(line)

    print(f"Найдено {args.mode}: {len(found)}")