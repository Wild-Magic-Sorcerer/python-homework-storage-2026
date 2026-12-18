import argparse
import os
import sys

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="копирование файла с заменами")

    parser.add_argument(
        "--input", "-i",
        required=True,
        help="входной файл"
    )

    parser.add_argument(
        "--output", "-o",
        required=True,
        help="выходной файл"
    )

    parser.add_argument(
        "--replace",
        default=None,
        help="заменить все вхождения OLD на NEW"
    )

    parser.add_argument(
        "--append-footer",
        default=None,
        help="Строка, добавляемая в конец выходного файла"
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Разрешить перезапись существующего выходного файла"
    )

    args = parser.parse_args()

    if not os.path.isfile(args.input):
        print(f"Ошибка: входной файл не найден: {args.input}", file=sys.stderr)
        sys.exit(2)

    if os.path.exists(args.output) and not args.overwrite:
        print(
            f"Ошибка: выходной файл уже существует: {args.output}. "
            f"Используйте --overwrite для перезаписи.",
            file=sys.stderr
        )
        sys.exit(2)

    try:
        with open(args.input, "r", encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"Ошибка чтения входного файла: {e}", file=sys.stderr)
        sys.exit(2)

    replacements = 0
    if args.replace is not None:
        if "=" not in args.replace:
            print("Ошибка: --replace должен быть в формате OLD=NEW", file=sys.stderr)
            sys.exit(2)
        old, new = args.replace.split("=", 1)
        if not old:
            print("Ошибка: OLD в --replace не может быть пустым", file=sys.stderr)
            sys.exit(2)
        replacements = text.count(old)
        text = text.replace(old, new)

    if args.append_footer is not None:
        if text and not text.endswith("\n"):
            text += "\n"
        text += args.append_footer
        if not text.endswith("\n"):
            text += "\n"

    try:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError as e:
        print(f"Ошибка записи выходного файла: {e}", file=sys.stderr)
        sys.exit(2)

    print(f"Выполнено замен: {replacements}")