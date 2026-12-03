#!/usr/bin/env python3

import re
import argparse

ENCODING = 'utf-8'
EXIT_ERROR = 1
NEWLINE = '\n'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Поиск строк со словом без учета регистра")
    parser.add_argument('-i', '--input', default=None)
    parser.add_argument('-o', '--output', default=None)
    parser.add_argument('word')
    args = parser.parse_args()

    if args.input is None:
        lines = []
        while True:
            try:
                lines.append(input())
            except EOFError:
                break
    else:
        try:
            with open(args.input, 'r', encoding=ENCODING) as f:
                lines = f.read().splitlines()
        except FileNotFoundError:
            print(f"Ошибка: файл '{args.input}' не найден.")
            raise SystemExit(EXIT_ERROR)

    word_pattern = re.compile(re.escape(args.word), re.IGNORECASE)
    matched_lines = [line for line in lines if word_pattern.search(line)]

    if args.output:
        with open(args.output, 'w', encoding=ENCODING) as f:
            for line in matched_lines:
                f.write(line + NEWLINE)
    else:
        for line in matched_lines:
            print(line)

    print(f"Найдено строк: {len(matched_lines)}")
