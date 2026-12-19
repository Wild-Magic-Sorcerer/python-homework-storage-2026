import argparse
import os
import re

EMAIL_PATTERN = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'


def extract_emails(text):
    """
    Находит все email-адреса в переданном тексте с помощью регулярного выражения
    :param text: исходный текст для поиска
    :return: список найденных email-адресов
    """
    return re.findall(EMAIL_PATTERN, text)


def read_file(file_path):
    """
    Читает содержимое текстового файла
    :param file_path: путь к входному файлу
    :return: содержимое файла в виде строки
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f'Входной файл не найден: {file_path}')

    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def write_emails(emails, output_path):
    """
    Записывает список email-адресов в выходной файл по одному на строку
    :param emails: список email-адресов
    :param output_path: путь к выходному файлу
    :return:
    """
    if not emails:
        return
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write('\n'.join(emails) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Скрипт для поиска email-адресов в текстовом файле')
    parser.add_argument('input_file', help='путь к входному текстовому файлу')
    parser.add_argument('--output', help='путь к выходному файлу для сохранения результатов')
    args = parser.parse_args()

    try:
        content = read_file(args.input_file)
    except FileNotFoundError as error:
        parser.error(str(error))

    found_emails = extract_emails(content)

    if args.output:
        write_emails(found_emails, args.output)
        print(f'Результаты сохранены в файл: {args.output}')
    else:
        for email in found_emails:
            print(email)

    print(f'Найдено email-адресов: {len(found_emails)}')
