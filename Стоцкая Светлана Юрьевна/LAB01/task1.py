#!/usr/bin/env python3

def check_difference(sequence):
    """
    Проверяет, есть ли в последовательности чисел повторяющиеся или все они различны.
    :param sequence: Последовательность чисел.
    :return: Строка с ответом, все числа различны или нет.
    """
    numbers_list = sequence.split()
    for number in numbers_list:
        try:
            int(number)
        except ValueError:
            return f"Было введено значение '{number}', не являющееся числом. Введите другую последовательность!"
    each_number = len(numbers_list)
    numbers_set = set(numbers_list)
    unique_numbers = len(numbers_set)
    if each_number != unique_numbers:
        return "Не все числа различны, есть совпадения."
    else:
        return "Все числа различны!"

if __name__ == '__main__':
    some_numbers = input("Введите какую-нибудь последовательность чисел (разделитель - пробел) ")
    final_answer = check_difference(some_numbers)
    print(f"Ответ: {final_answer}")
