import argparse
import re

DEFAULT_INPUT_FILE = 'input.txt'


def find_lines_with_word(lines, word):
    """
    Находит все строки, содержащие указанное слово без учёта регистра
    :param lines: список строк для поиска
    :param word: искомое слово
    :return: список строк, в которых найдено слово
    """
    pattern = re.compile(rf'\b{re.escape(word)}\b', re.IGNORECASE)
    return [line.rstrip('\n') for line in lines if pattern.search(line)]


def read_lines(file_path):
    """
    Читает содержимое текстового файла построчно
    :param file_path: путь к входному файлу
    :return: список строк из файла
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.readlines()
    except FileNotFoundError as error:
        raise FileNotFoundError(f'Входной файл не найден: {file_path}') from error


def write_lines(lines, output_path):
    """
    Записывает найденные строки в выходной файл
    :param lines: список строк для записи
    :param output_path: путь к выходному файлу
    :return:
    """
    with open(output_path, 'w', encoding='utf-8') as file:
        if lines:
            file.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Скрипт для поиска строк с заданным словом в текстовом файле')
    parser.add_argument('word', help='слово для поиска в файле')
    parser.add_argument('--input',default=DEFAULT_INPUT_FILE, help=f'путь к входному файлу (по умолчанию {DEFAULT_INPUT_FILE})')
    parser.add_argument('--output', help='путь к выходному файлу для сохранения результатов')
    args = parser.parse_args()

    try:
        file_lines = read_lines(args.input)
    except FileNotFoundError as error:
        parser.error(str(error))

    matched_lines = find_lines_with_word(file_lines, args.word)

    if args.output:
        write_lines(matched_lines, args.output)
        print(f'Результаты сохранены в файл: {args.output}')
    else:
        for line in matched_lines:
            print(line)

    print(f'Найдено строк: {len(matched_lines)}')
