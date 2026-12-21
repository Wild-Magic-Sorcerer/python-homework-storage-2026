#!/usr/bin/env python3

import argparse

EXIT_INVALID = 2
MODE_OVERWRITE = "w"
MODE_EXCLUSIVE = "x"
REPLACE_SEPARATOR = "="
FOOTER_SEPARATOR = "\n"


parser = argparse.ArgumentParser(description="Копирование файла с заменами")
parser.add_argument("--input", required=True, help="Входной файл")
parser.add_argument("--output", required=True, help="Выходной файл")
parser.add_argument("--replace", metavar="OLD=NEW", help="Заменить все вхождения OLD на NEW")
parser.add_argument("--append-footer", help="Текст, добавляемый в конец выходного файла")
parser.add_argument("--force", action="store_true", help="Разрешить перезапись существующего выходного файла")
args = parser.parse_args()

try:
    with open(args.input, "r", encoding="utf-8") as file:
        text = file.read()
except FileNotFoundError:
    parser.error(f"входной файл {args.input} не найден")

replace_count = 0
if args.replace:
    if REPLACE_SEPARATOR not in args.replace:
        parser.error("--replace должен быть в формате OLD=NEW")
    old, new = args.replace.split(REPLACE_SEPARATOR, 1)
    replace_count = text.count(old)
    text = text.replace(old, new)

if args.append_footer is not None:
    if text and not text.endswith(FOOTER_SEPARATOR):
        text += FOOTER_SEPARATOR
    text += args.append_footer
    if not text.endswith(FOOTER_SEPARATOR):
        text += FOOTER_SEPARATOR

mode = MODE_OVERWRITE if args.force else MODE_EXCLUSIVE
try:
    with open(args.output, mode, encoding="utf-8") as file:
        file.write(text)
except FileExistsError:
    parser.error(f"файл {args.output} уже существует, используйте флаг перезаписи")

print(f"Выполнено замен - {replace_count}")
