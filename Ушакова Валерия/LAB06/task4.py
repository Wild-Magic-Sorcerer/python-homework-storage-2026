#!/usr/bin/env python3
"""Поиск совпадений по регулярному выражению в файле."""

import argparse
import re

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Поиск совпадений с regex в файле')
    parser.add_argument('pattern', help='Регулярное выражение для поиска')
    parser.add_argument('input_file', help='Путь к входному файлу')
    parser.add_argument('--output_file', default=None, help='Файл для сохранения результатов')

    args = parser.parse_args()

    try:
        compiled_pattern = re.compile(args.pattern)
    except re.error:
        parser.error(f'Некорректный паттерн: {args.pattern}')

    try:
        with open(args.input_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        parser.error(f'Файл "{args.input_file}" не найден')

    matches = compiled_pattern.findall(content)

    if args.output_file:
        with open(args.output_file, 'w', encoding='utf-8') as f:
            for match in matches:
                f.write(str(match) + '\n')
        print(f'Найдено {len(matches)} совпадений. Сохранено в "{args.output_file}"')
    else:
        for match in matches:
            print(match)
        print(f'\nВсего найдено совпадений: {len(matches)}')
