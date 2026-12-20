#!/usr/bin/env python3


STANDARD_DELIMITED: str = ' '
GL: str = 'уеыаоэяиюё'
MARKS: str = '.,!;:?-'


if __name__ == '__main__':
    text: str = input('Введи слова через пробел').strip()

    if not text:
        print('Неправильно, попробуй еще раз')

    else:
        words: tuple[str, ...] = tuple(text.split(STANDARD_DELIMITED))
        unique_words: int = len(set(words))

        gl: int = 0
        sogl: int = 0
        marks: int = 0

        for n in text:
            if n.casefold() in GL:
                gl += 1

            elif n.isalpha():
                sogl += 1

            elif n in MARKS:
                marks += 1

        print(f'Кол-во уникальных слов: {unique_words}')
        print(f'Кол-во гласных: {gl}')
        print(f'Кол-во согласных: {sogl}')
        print(f'Кол-во знаков препинания: {marks}')
