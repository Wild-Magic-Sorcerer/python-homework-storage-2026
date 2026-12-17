#!/usr/bin/env python3
"""Утилита поиска данных в тексте по выбранному режиму."""

import argparse
import re

MODES = {
    'digits': r'\b\d+\b',
    'phones': r'\+7\d{10}|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}|\b\d{2}-\d{2}-\d{2}\b|\b\d{6}\b',
    'domains': r'\b(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}\b',
    'urls': r'https?://[^\s]+'
}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Утилита поиска данных в тексте')
    parser.add_argument('mode', choices=MODES.keys(), help='Режим поиска')
    parser.add_argument('input_file', help='Путь к входному файлу')
    parser.add_argument('--output', default=None, help='Путь к выходному файлу')

    args = parser.parse_args()

    try:
        with open(args.input_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        parser.error(f'Файл "{args.input_file}" не найден')

    pattern = MODES[args.mode]
    matches = re.findall(pattern, content)
    count = len(matches)

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            for match in matches:
                f.write(match + '\n')
        print(f'Найдено {count} значений (режим: {args.mode}). Сохранено в "{args.output}"')
    else:
        for match in matches:
            print(match)
        print(f'\nВсего найдено ({args.mode}): {count}')
