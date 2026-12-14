#!/usr/bin/env python3

from functools import wraps
import random

CALLS_BY_DEFAULT = 3
LOW_RANDOM = 1
HIGH_RANDOM = 10

def repeat(times):
    """
    Декоратор-фабрика: оборачивает функцию так, чтобы она вызывалась times раз.

    Перед каждым запуском печатает сообщение с номером попытки.
    Возвращает список результатов всех вызовов.

    Args:
        times: сколько раз вызывать декорируемую функцию.

    Returns:
        Декоратор, оборачивающий исходную функцию.
    """
    def decorator(func):
        """
        Принимает декорируемую функцию и возвращает её обёртку.

        Args:
            func: исходная функция.

        Returns:
            Функция-wrapper, вызывающая func times раз.
        """
        @wraps(func)
        def wrapper(*args, **kwargs):
            """
            Вызывает исходную функцию times раз, собирая результаты.

            Args:
                *args: позиционные аргументы исходной функции.
                **kwargs: именованные аргументы исходной функции.

            Returns:
                Список результатов всех вызовов.
            """
            collected = []
            for attempt in range(1, times + 1):
                print(f"[Запуск {attempt}/{times}] {func.__name__}...")
                collected.append(func(*args, **kwargs))
            print(f"'{func.__name__}' вызвана {times} раз(а).\n")
            return collected
        return wrapper
    return decorator

def cube(value):
    """
    Возвращает куб числа.

    Args:
        value: число.

    Returns:
        value ** 3.
    """
    return value ** 3

@repeat(CALLS_BY_DEFAULT)
def cubed(value):
    """
    Демонстрация: куб числа value, обёрнутый декоратором.

    Args:
        value: число.

    Returns:
        Куб числа (внутри — список из CALLS_BY_DEFAULT результатов,
        потому что функция обёрнута декоратором).
    """
    return cube(value)

@repeat(5)
def random_range_sum():
    """
    Суммирует два случайных целых числа из диапазона [LOW_RANDOM, HIGH_RANDOM].

    Args:
        нет.

    Returns:
        Кортеж (a, b, a + b).
    """
    a = random.randint(LOW_RANDOM, HIGH_RANDOM)
    b = random.randint(LOW_RANDOM, HIGH_RANDOM)
    return a, b, a + b

@repeat(4)
def random_square_root():
    """
    Берёт случайное целое из диапазона и возвращает его квадратный корень.

    Args:
        нет.

    Returns:
        Кортеж (число, sqrt(число)).
    """
    n = random.randint(LOW_RANDOM, HIGH_RANDOM)
    return n, round(n ** 0.5, 3)

if __name__ == "__main__":

    print("1. Вызов cubed(3):")
    first = cubed(3)
    print(f"Результаты: {first}\n")

    print(f"2. Вызов random_range_sum() (диапазон {LOW_RANDOM}–{HIGH_RANDOM}):")
    second = random_range_sum()
    print("Результаты:")
    for a, b, total in second:
        print(f"{a} + {b} = {total}")
    print()

    print(f"3. Вызов random_square_root() (диапазон {LOW_RANDOM}–{HIGH_RANDOM}):")
    third = random_square_root()
    print("Результаты:")
    for number, root in third:
        print(f"sqrt({number}) ≈ {root}")
