import argparse
import re
import sys

WORD_PATTERN = r"\b{}\b"

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Поиск строк с указанным словом")

    parser.add_argument(
        "--input", "-i",
        default=None,
        help="Входной файл для чтения (если не указан — читаем из терминала)"
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Файл для сохранения результата, если не указан — вывод в терминал"
    )
    parser.add_argument("word", help="Слово для поиска")

    args = parser.parse_args()

    if args.input is not None:
        try:
            with open(args.input, "r", encoding="utf-8") as f:
                lines = f.readlines()
        except FileNotFoundError:
            print(f"Ошибка: файл {args.input} не найден", file=sys.stderr)
            sys.exit(2)
        except OSError as e:
            print(f"Ошибка чтения файла: {e}", file=sys.stderr)
            sys.exit(2)
    else:
        lines = sys.stdin.readlines()

    pattern = re.compile(WORD_PATTERN.format(re.escape(args.word)), re.IGNORECASE)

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