#!/usr/bin/env python3

import re
import argparse

DIGITS_REGEX = re.compile(r'-?\b\d+(?:\.\d+)?\b')
PHONE_SIMPLE_REGEX = re.compile(r'\+7\d{10}\b')
PHONE_FORMATTED_REGEX = re.compile(r'\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}\b')
PHONE_SHORT_REGEX = re.compile(r'\b(?:\d{2}-\d{2}-\d{2}|\d{6})\b')
DOMAIN_REGEX = re.compile(
    r'\b(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+[A-Za-z]{2,}\b'
)
URL_REGEX = re.compile(r'https?://[^\s<>"\')\]]+')

PHONE_COMBINED_REGEX = re.compile(
    rf'{PHONE_SIMPLE_REGEX.pattern}|{PHONE_FORMATTED_REGEX.pattern}|{PHONE_SHORT_REGEX.pattern}'
)

VALID_MODES = {'digits', 'phones', 'domains', 'urls'}
ENCODING = 'utf-8'
EXIT_ERROR = 1
NEWLINE = '\n'
STAT_HEADER_TEMPLATE = '=== {} ==='

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Поиск чисел, телефонов, доменов и URL")
    parser.add_argument('-i', '--input', required=True)
    parser.add_argument('-o', '--output', default=None)
    parser.add_argument('modes', nargs='+')
    args = parser.parse_args()

    invalid_modes = set(args.modes) - VALID_MODES
    if invalid_modes:
        print(f"Ошибка: недопустимые режимы: {', '.join(invalid_modes)}")
        print(f"Допустимые: {', '.join(VALID_MODES)}")
        raise SystemExit(EXIT_ERROR)

    try:
        with open(args.input, 'r', encoding=ENCODING) as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Ошибка: файл '{args.input}' не найден.")
        raise SystemExit(EXIT_ERROR)

    result = {}

    if 'digits' in args.modes:
        result['digits'] = DIGITS_REGEX.findall(text)

    if 'phones' in args.modes:
        result['phones'] = [m.group(0) for m in PHONE_COMBINED_REGEX.finditer(text)]

    if 'domains' in args.modes:
        result['domains'] = DOMAIN_REGEX.findall(text)

    if 'urls' in args.modes:
        result['urls'] = URL_REGEX.findall(text)

    output_lines = []
    for mode in args.modes:
        if mode in result:
            output_lines.append(STAT_HEADER_TEMPLATE.format(mode))
            for val in result[mode]:
                output_lines.append(val)
            output_lines.append('')

    if args.output:
        with open(args.output, 'w', encoding=ENCODING) as f:
            f.write(NEWLINE.join(output_lines))
    else:
        print(NEWLINE.join(output_lines))

    print("Статистика:")
    for mode, values in result.items():
        print(f"  {mode}: {len(values)}")
