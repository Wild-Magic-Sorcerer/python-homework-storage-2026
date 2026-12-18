#!/usr/bin/env python3

import re
import argparse

EMAIL_REGEX = re.compile(r'\b[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b')
ENCODING = 'utf-8'
EXIT_ERROR = 1
NEWLINE = '\n'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Поиск email-адресов")
    parser.add_argument('input_file')
    parser.add_argument('output_file', nargs='?', default=None)
    args = parser.parse_args()

    try:
        with open(args.input_file, 'r', encoding=ENCODING) as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Ошибка: входной файл '{args.input_file}' не существует.")
        raise SystemExit(EXIT_ERROR)

    emails = EMAIL_REGEX.findall(text)

    if args.output_file:
        with open(args.output_file, 'w', encoding=ENCODING) as f:
            for e in emails:
                f.write(e + NEWLINE)
    else:
        for e in emails:
            print(e)

    print(f"Найдено email-адресов: {len(emails)}")
