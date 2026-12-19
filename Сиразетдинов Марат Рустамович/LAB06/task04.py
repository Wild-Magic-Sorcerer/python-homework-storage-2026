import argparse
import re


def compile_pattern(pattern_text):
    """
    Компилирует регулярное выражение и проверяет его синтаксис
    :param pattern_text: строка с регулярным выражением
    :return: скомпилированный объект регулярного выражения
    """
    try:
        return re.compile(pattern_text)
    except re.error as error:
        raise ValueError(f'Ошибка в регулярном выражении: {error}') from error


def find_matches(text, pattern):
    """
    Находит все совпадения с регулярным выражением в переданном тексте
    :param text: исходный текст для поиска
    :param pattern: скомпилированный объект регулярного выражения
    :return: список найденных совпадений
    """
    matches = []
    for match in pattern.finditer(text):
        matches.append(match.group(0))
    return matches


def read_file(file_path):
    """
    Читает содержимое тексмтового файла
    :param file_path: путь к входному файлу
    :return: содержимое файла в виде строки
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError as error:
        raise FileNotFoundError(f'Входной файл не найден: {file_path}') from error


def write_matches(matches, output_path):
    """
    Записывает найденные совпадения в выходной файл по одному на строку
    :param matches: список найденных совпадений
    :param output_path: путь к выходному файлу
    :return:
    """
    with open(output_path, 'w', encoding='utf-8') as file:
        if matches:
            file.write('\n'.join(matches) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Скрипт для поиска совпадений по регулярному выражению в файле')
    parser.add_argument('input_file', help='путь к входному текстовому файлу')
    parser.add_argument('pattern', help='паттерн выражения для поиска')
    parser.add_argument('--output', help='путь к выходному файлу для сохранения результатов')
    args = parser.parse_args()

    try:
        compiled_pattern = compile_pattern(args.pattern)
        content = read_file(args.input_file)
    except (ValueError, FileNotFoundError) as error:
        parser.error(str(error))

    found_matches = find_matches(content, compiled_pattern)

    if args.output:
        write_matches(found_matches, args.output)
        print(f'Результаты сохранены в файл: {args.output}')
    else:
        for item in found_matches:
            print(item)

    print(f'Найдено совпадений: {len(found_matches)}')
