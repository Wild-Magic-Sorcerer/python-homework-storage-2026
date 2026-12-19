import argparse
import re

PATTERNS = {
    'digits': r'\b\d+(?:[.,]\d+)?\b', #верные ли паттерны
    'phones': (
        r'(?<!\w)(?:'
        r'\+7\d{10}'
        r'|\+7-\(\d{3}\)-\d{3}-\d{2}-\d{2}'
        r'|\d{2}-\d{2}-\d{2}'
        r'|\d{6}'
        r')(?!\w)'
    ),
    'domains': r'(?<![/@\w.-])(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(?![/\w.-])',
    'urls': r'https?://[^\s<>"\']+',
}

MODE_TITLES = {
    'digits': 'Числа',
    'phones': 'Телефонные номера',
    'domains': 'Доменные имена',
    'urls': 'Ссылки',
}


def extract_by_modes(text, modes):
    """
    Находит в тексте значения в соответствии с выбранными режимами поиска
    :param text: исходный текст для анализа
    :param modes: список выбранных режимов поиска
    :return: словарь с найденными значениями для каждого режима
    """
    results = {}
    for mode in modes:
        pattern = re.compile(PATTERNS[mode])
        results[mode] = [match.group(0) for match in pattern.finditer(text)]
    return results


def format_results(results):
    """
    Структурирует найденные значения по категориям в список строк для вывода
    :param results: словарь с найденными значениями по режимам
    :return: список отформатированных строк
    """
    formatted_lines = []
    for mode, items in results.items():
        formatted_lines.append(f'=== {MODE_TITLES[mode]} ({len(items)}) ===')
        if items:
            formatted_lines.extend(items)
        else:
            formatted_lines.append('Ничего не найдено')
        formatted_lines.append('')
    return formatted_lines


def read_file(file_path):
    """
    Читает содержимое текстового файла
    :param file_path: путь к входному файлу
    :return: содержимое файла в виде строки
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except OSError as error:
        raise OSError(f'Ошибка при чтении файла {file_path}: {error.strerror}') from error


def write_lines(lines, output_path):
    """
    Записывает отфрматированные строки в выходной файл по одному на строку
    :param lines: список строк для записи
    :param output_path: путь к выходному файлу
    :return:
    """
    try:
        with open(output_path, 'w', encoding='utf-8') as file:
            if lines:
                file.write('\n'.join(lines).rstrip() + '\n')
    except OSError as error:
        raise OSError(f'Ошибка при записи в файл {output_path}: {error.strerror}') from error


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Скрипт для извлечения чисел, телефонов, доменных имен и ссылок из файла')
    parser.add_argument('input_file', help='путь к входному текстовому файлу')
    parser.add_argument('modes', nargs='+',choices=list(PATTERNS.keys()), help='режимы поиска')
    parser.add_argument('--output', help='путь к выходному файлу для сохранения результатов')
    args = parser.parse_args()

    selected_modes = list(dict.fromkeys(args.modes))

    try:
        content = read_file(args.input_file)
    except OSError as error:
        parser.error(str(error))

    extracted = extract_by_modes(content, selected_modes)
    output_lines = format_results(extracted)

    if args.output:
        try:
            write_lines(output_lines, args.output)
        except OSError as error:
            parser.error(str(error))
        print(f'Результаты сохранены в файл: {args.output}')
    else:
        for line in output_lines:
            print(line)

    print('Статистика найденных значений:')
    for mode in selected_modes:
        print(f'- {MODE_TITLES[mode]} ({mode}): {len(extracted[mode])}')
