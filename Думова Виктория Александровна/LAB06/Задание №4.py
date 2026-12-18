#!/usr/bin/env python3

import re
import argparse

ENCODING = 'utf-8'
EXIT_ERROR = 1
NEWLINE = '\n'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Поиск по регулярному выражению")
    parser.add_argument('-i', '--input', required=True)
    parser.add_argument('-o', '--output', default=None)
    parser.add_argument('pattern')
    args = parser.parse_args()

    try:
        regex = re.compile(args.pattern)
    except re.error as e:
        print(f"Ошибка в регулярном выражении: {e}")
        raise SystemExit(EXIT_ERROR)

    try:
        with open(args.input, 'r', encoding=ENCODING) as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Ошибка: файл '{args.input}' не найден.")
        raise SystemExit(EXIT_ERROR)

    raw_matches = regex.findall(text)
    matches = [m if isinstance(m, str) else ' '.join(m) for m in raw_matches]

    if args.output:
        with open(args.output, 'w', encoding=ENCODING) as f:
            for m in matches:
                f.write(m + NEWLINE)
    else:
        for m in matches:
            print(m)

    print(f"Найдено совпадений: {len(matches)}")
