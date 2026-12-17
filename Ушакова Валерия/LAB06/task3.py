#!/usr/bin/env python3
"""Поиск строк в лог-файле по дате."""

import argparse
import re

DATE_PATTERN = r'^\d{4}-\d{2}-\d{2}$'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск строк в лог-файле по дате')
    parser.add_argument('date', help='Дата для поиска (YYYY-MM-DD)')
    parser.add_argument('input_file', help='Путь к входному лог-файлу')
    parser.add_argument('--output_file', default=None, help='Путь к выходному файлу')

    args = parser.parse_args()

    if not re.match(DATE_PATTERN, args.date):
        parser.error('Дата должна быть в формате YYYY-MM-DD')

    try:
        with open(args.input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        parser.error(f'Файл "{args.input_file}" не найден')

    matched_lines = [line.rstrip('\n') for line in lines if args.date in line]

    if args.output_file:
        with open(args.output_file, 'w', encoding='utf-8') as f:
            for line in matched_lines:
                f.write(line + '\n')
    else:
        for line in matched_lines:
            print(line)

    print(f'\nКоличество найденных строк: {len(matched_lines)}')
