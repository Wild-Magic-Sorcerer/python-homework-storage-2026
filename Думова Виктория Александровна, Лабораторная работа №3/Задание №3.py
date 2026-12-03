#!/usr/bin/env python3

import random

COUNT_OF_ITEMS = 20
LOWER_LIMIT = -100
UPPER_LIMIT = 100

def build_random_sequence(count, low, high):
    """
    Создаёт список случайных целых чисел в заданном диапазоне.

    Args:
        count: сколько чисел сгенерировать.
        low: нижняя граница (включительно).
        high: верхняя граница (включительно).

    Returns:
        Список случайных целых чисел.
    """
    return [random.randint(low, high) for _ in range(count)]

def display_result(title, sequence):
    """
    Печатает заголовок с количеством элементов и сам список.

    Args:
        title: подпись к результату.
        sequence: список чисел для вывода.

    Returns:
        None.
    """
    print(f"{title} ({len(sequence)} шт.):")
    print(sequence)
    print()

if __name__ == "__main__":

    source = build_random_sequence(COUNT_OF_ITEMS, LOWER_LIMIT, UPPER_LIMIT)
    print(f"Исходный список ({len(source)} чисел):")
    print(source)
    print()

    only_by_three = list(filter(
        lambda n: n % 3 == 0 and n % 9 != 0,
        source,
    ))
    display_result("Делятся на 3, но не на 9", only_by_three)

    big_by_module = list(filter(
        lambda n: abs(n) > 20,
        source,
    ))
    display_result("|x| > 20", big_by_module)

    mixed = list(filter(
        lambda n: n % 3 == 0 and n % 9 != 0 and abs(n) > 20,
        source,
    ))
    display_result("Оба условия одновременно", mixed)
