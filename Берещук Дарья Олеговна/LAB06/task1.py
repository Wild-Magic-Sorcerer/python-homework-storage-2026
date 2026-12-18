import argparse
import re
import sys

EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="поиск email адресов в файле")

    parser.add_argument("input", help="входной файл для чтения")
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="файл для сохранения результата, если не указан, вывод в терминал"
    )

    args = parser.parse_args()

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"ошибка: файл {args.input} не найден", file=sys.stderr)
        sys.exit(2)
    except OSError as e:
        print(f"ошибка чтения файла: {e}", file=sys.stderr)
        sys.exit(2)

    emails = re.findall(EMAIL_PATTERN, text)

    if args.output is not None:
        try:
            with open(args.output, "w", encoding="utf-8") as f:
                for email in emails:
                    f.write(email + "\n")
        except OSError as e:
            print(f"Ошибка записи в файл: {e}", file=sys.stderr)
            sys.exit(2)
    else:
        for email in emails:
            print(email)

    print(f"Найдено email адресов: {len(emails)}")