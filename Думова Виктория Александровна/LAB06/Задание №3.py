#!/usr/bin/env python3

import re
import argparse
from datetime import datetime

DATE_FORMAT = '%Y-%m-%d'
ENCODING = 'utf-8'
EXIT_ERROR = 1
NEWLINE = '\n'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Фильтр лога по дате")
    parser.add_argument('-i', '--input', required=True)
    parser.add_argument('-o', '--output', default=None)
    parser.add_argument('date')
    args = parser.parse_args()

    try:
        datetime.strptime(args.date, DATE_FORMAT)
    except ValueError:
        print(f"Ошибка: дата '{args.date}' не соответствует формату YYYY-MM-DD.")
        raise SystemExit(EXIT_ERROR)

    try:
        with open(args.input, 'r', encoding=ENCODING) as f:
            lines = f.read().splitlines()
    except FileNotFoundError:
        print(f"Ошибка: файл '{args.input}' не найден.")
        raise SystemExit(EXIT_ERROR)

    date_pattern = re.compile(r'\b' + re.escape(args.date) + r'\b')
    matched_lines = [line for line in lines if date_pattern.search(line)]

    if args.output:
        with open(args.output, 'w', encoding=ENCODING) as f:
            for line in matched_lines:
                f.write(line + NEWLINE)
    else:
        for line in matched_lines:
            print(line)

    print(f"Найдено строк: {len(matched_lines)}"
