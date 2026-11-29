"""Извлекает email-адреса из текста и подсчитывает их вхождения."""

import re

from text_io import make_parser, read_text, write_lines


def find_emails(text: str) -> list[str]:
    """Ищет email-адреса в тексте.

    :param text: Исходный текст файла
    :return: Адреса в порядке появления, включая повторы
    """
    name_part = r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~-]+"
    pattern = (
        rf"(?<![\w.+@-]){name_part}(?:\.{name_part})*@"
        r"(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+"
        r"[A-Za-z]{2,63}(?![\w@-]|\.[\w-])"
    )
    return re.findall(pattern, text)


if __name__ == "__main__":
    parser = make_parser("Найти email-адреса в тексте.")
    args = parser.parse_args()
    emails = find_emails(read_text(args.input))
    write_lines(emails, args.output)
    print(f"Найдено адресов: {len(emails)}")
