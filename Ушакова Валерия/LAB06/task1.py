#!/usr/bin/env python3
"""Поиск email-адресов в текстовом файле."""

import argparse
import re

EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск email-адресов в файле')
    parser.add_argument('input_file', help='Входной текстовый файл')
    parser.add_argument('--output', default=None, help='Выходной файл')

    args = parser.parse_args()

    try:
        with open(args.input_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        parser.error(f'Файл "{args.input_file}" не найден!')

    emails = re.findall(EMAIL_PATTERN, content)

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            for email in emails:
                f.write(email + '\n')
        print(f'Найдено {len(emails)} email-адресов. Сохранено в "{args.output}"')
    else:
        for email in emails:
            print(email)
        print(f'\nВсего найдено: {len(emails)} email-адресов')
