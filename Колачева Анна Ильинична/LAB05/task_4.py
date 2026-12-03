#!/usr/bin/env python3


import argparse


def parse_replace_arg(value):
    """
    Разбирает аргумент замены в формате OLD=NEW
    :param value: Строка вида 'OLD=NEW'
    :return: Кортеж (old, new)
    :raises argparse.ArgumentTypeError: Если формат неверный
    """
    parts = value.split('=', 1)
    if len(parts) != 2:
        raise argparse.ArgumentTypeError(
            f"Неверный формат замены '{value}'. Ожидалось: OLD=NEW"
        )
    return parts[0], parts[1]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Копирование и обработка файлов')

    parser.add_argument('--input', required=True, help='Входной файл')
    parser.add_argument('--output', required=True, help='Выходной файл')
    parser.add_argument(
        '--replace',
        type=parse_replace_arg,
        default=None,
        help='Замена текста в формате OLD=NEW')
    
    parser.add_argument('--text_end', default=None, help='Текст для добавления в конец')
    
    parser.add_argument('--rewrite', action='store_true', help='Разрешить перезапись')

    args = parser.parse_args()

    try:
        with open(args.input, 'r') as f:
            content = f.read()
    except FileNotFoundError:
        parser.error(f'Входной файл "{args.input}" не найден!')

    if not args.rewrite:
        try:
            with open(args.output, 'r'):
                pass
            parser.error(f'Файл "{args.output}" уже существует! Используйте --rewrite для перезаписи.')
        except FileNotFoundError:
            pass

    replace_count = 0
    if args.replace is not None:
        old_str, new_str = args.replace
        replace_count = content.count(old_str)
        content = content.replace(old_str, new_str)

    if args.text_end is not None:
        content += '\n' + args.text_end
    with open(args.output, 'w') as f:
        f.write(content)

    print(f'Выполнено замен: {replace_count}')
    print(f'Результат сохранён в "{args.output}"')
