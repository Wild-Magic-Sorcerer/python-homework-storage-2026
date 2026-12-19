import argparse
from datetime import datetime
import re

DATE_FORMAT = '%Y-%m-%d'


def validate_date(date_text):
    """
    Проверяет корректность формата и существование указанной даты
    :param date_text: строка с датой для проверки
    :return: проверенная строка с датой
    """
    try:
        datetime.strptime(date_text, DATE_FORMAT)
    except ValueError as error:
        raise ValueError(
            f'Неверный формат даты: {date_text}. Ожидается YYYY-MM-DD'
        ) from error
    return date_text


def filter_logs_by_date(lines, target_date):
    """
    Находит все строки лога, содержащие указанную дату, с помощью регулярного выражения
    :param lines: список строк лог-файла
    :param target_date: дата в формате YYYY-MM-DD
    :return: список строк с найденной датой
    """
    pattern = re.compile(rf'(?<!\d){re.escape(target_date)}(?!\d)')
    return [line.rstrip('\n') for line in lines if pattern.search(line)]


def read_log_file(file_path):
    """
    Читает содержимое лог-файла построчно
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
    parser = argparse.ArgumentParser(
        description='Скрипт для фильтрации строк файла по дате'
    )
    parser.add_argument('input_file', help='путь к входному файлу')
    parser.add_argument('date', help='дата для поиска')
    parser.add_argument('--output', help='путь к файлу для сохранения результатов')
    args = parser.parse_args()

    try:
        valid_date = validate_date(args.date)
        log_lines = read_log_file(args.input_file)
    except (ValueError, FileNotFoundError) as error:
        parser.error(str(error))

    matched_lines = filter_logs_by_date(log_lines, valid_date)

    if args.output:
        write_lines(matched_lines, args.output)
        print(f'Результаты сохранены в файл: {args.output}')
    else:
        for line in matched_lines:
            print(line)

    print(f'Найдено строк: {len(matched_lines)}')
