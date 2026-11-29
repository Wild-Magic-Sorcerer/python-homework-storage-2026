#!/usr/bin/env python3

import random


def generate_numbers() -> list:
    """
    Генерирует список из 20 случайных целых чисел.

    :return: список из 20 целых чисел от -100 до 100
    """
    return [random.randint(-100, 100) for _ in range(20)]


if __name__ == "__main__":
    numbers = generate_numbers()

    div_3_not_9 = list(filter(lambda x: x % 3 == 0 and x % 9 != 0, numbers))
    abs_gt_20 = list(filter(lambda x: abs(x) > 20, numbers))
    both = list(filter(
        lambda x: x % 3 == 0 and x % 9 != 0 and abs(x) > 20,
        numbers,
    ))

    print(div_3_not_9, len(div_3_not_9))
    print(abs_gt_20, len(abs_gt_20))
    print(both, len(both))
