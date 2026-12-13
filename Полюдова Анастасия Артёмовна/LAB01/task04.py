#!/usr/bin/env python3


STANDARD_DELIMITED: str = ' '

SPELLS: dict[str, str] = {
    'Cold_Snap': '111',
    'Ghost_Walk': '112',
    'Ice_Wall': '113',
    'EMP': '222',
    'Tornado': '221',
    'Alacrity': '223',
    'Sun_Strike': '333',
    'Forge_Spirit': '331',
    'Meteor': '332',
    'Deafening_Blast': '123',
}


def encode(text: str):
    """
    Функция, которая преобразует названия заклинаний в числовую последовательность.

    :param text: Строка с названиями заклинаний.
    
    :return: Строка с числовой последовательностью. 
    """
    result: list[str] = []

    for skill in text.split(STANDARD_DELIMITED):
        if skill in SPELLS:
            result.append(SPELLS[skill])
        else:
            result.append(skill)

    return STANDARD_DELIMITED.join(result)


def decode(text: str):
    """
    Функция, которая преобразует числовую последовательность в названия заклинаний.

    :param text: Строка с числовой последовательностью.
    
    :return: Строка с названиями заклинаний.
    """
    result: list[str] = []

    reverse_spells: dict[str, str] = {
        code: skill for skill, code in SPELLS.items()}

    for number in text.split(STANDARD_DELIMITED):
        if number in reverse_spells:
            result.append(reverse_spells[number])
        else:
            result.append(number)

    return STANDARD_DELIMITED.join(result)


if __name__ == '__main__':
    choice: str = input('Выберите режим: '
        '1 - кодирование, '
        '2 - декодирование: '
    ).strip()

    match choice:
        case '1':
            text: str = input('Введите названия заклинаний через пробел: ').strip()

            if not text:
                print('Строка не должна быть пустой')
            else:
                print('Числовая последовательность:', encode(text))

        case '2':
            text: str = input('Введите числа через пробел: ').strip()

            if not text:
                print('Строка не должна быть пустой')
            else:
                print('Заклинания:', decode(text))

        case _:
            print('Неверный выбор')
