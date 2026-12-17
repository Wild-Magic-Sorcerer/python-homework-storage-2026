#!/usr/bin/env python3


STANDARD_DELIMITED: str = ' '


def function(value: list[int]):
    """
    Функция, проверяющая все ли числа различны.
    
    :param value: Список целых чисел.
    """
    return len(value) == len(set(value))


def same(value: list[int]):
    """
    Функция, которая возвращает список повторяющихся чисел.
    
    :param value: Список целых чисел.
    
    :return: Список чисел, встречающихся более одного раза.
    """
    return [number for number in set(value) if value.count(number) > 1]


if __name__ == '__main__':
    all_is_fine: bool = True

    while all_is_fine:
        try:
            text: str = input('Введи числа через пробел:').strip()

            if not text:
                print('Неправильно, попробуй еще раз')
            else:
                numbers: list[int] = [int(number) for number in text.split(STANDARD_DELIMITED)]
                all_is_fine = False

        except ValueError:
            print('Неправильно, введи только целые числа')

    if function(numbers):
        print('Все числа различны')
    else:
        double: list[int] = same(numbers)
        print('Есть повторы:', double)
