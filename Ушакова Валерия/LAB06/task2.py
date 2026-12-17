#!/usr/bin/env python3
"""Поиск строк по слову в файле."""

import argparse
import re

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск строк по слову в файле')
    parser.add_argument('word', help='Слово для поиска')
    parser.add_argument('input_file', help='Путь к входному файлу')
    parser.add_argument('--output', default=None, help='Файл для сохранения результатов')

    args = parser.parse_args()

    try:
        with open(args.input_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
    except FileNotFoundError:
        parser.error(f'Файл "{args.input_file}" не найден!')

    pattern = re.compile(rf'\b{re.escape(args.word)}\b', re.IGNORECASE)
    matched_lines = [line for line in lines if pattern.search(line)]

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.writelines(matched_lines)
        print(f'Найдено {len(matched_lines)} строк. Сохранено в "{args.output}"')
    else:
        print(f'Найдено {len(matched_lines)} строк:')
        for line in matched_lines:
            print(line, end='')
