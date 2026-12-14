#!/usr/bin/env python3

from functools import reduce

REQUIRED_LENGTH = 7

def looks_like_integer(text):
    """
    Проверяет, является ли строка целым числом (возможно со знаком).

    Args:
        text: строка для проверки.

    Returns:
        True, если это целое число; иначе False.
    """
    stripped = text.lstrip('+-')
    return bool(stripped) and stripped.isdigit()

def collect_words():
    """
    Запрашивает у пользователя слова, отбрасывая числа.

    Пустая строка завершает ввод, 'стоп'/'stop' — отменяет его.

    Args:
        нет.

    Returns:
        Список слов или пустой список при отмене.
    """
    print("Введите слова через пробел.")
    print("Пустая строка — завершить, 'стоп' — отменить.\n")

    collected = []

    while True:
        line = input("Ввод: ").strip()

        if line.lower() in ("стоп", "stop"):
            print("Ввод отменён.")
            return []

        if not line:
            if collected:
                print("Ввод завершён.")
            return collected

        for piece in line.split():
            if looks_like_integer(piece):
                print(f"'{piece}' — число, пропускаю.")
            else:
                collected.append(piece)

def keep_long_words(sequence, threshold):
    """
    Оставляет слова длиной не меньше threshold.

    Args:
        sequence: исходный список слов.
        threshold: минимально допустимая длина.

    Returns:
        Отфильтрованный список слов.
    """
    return list(filter(lambda w: len(w) >= threshold, sequence))

def to_length_pairs(sequence):
    """
    Превращает слова в кортежи (слово, длина).

    Args:
        sequence: список слов.

    Returns:
        Список кортежей (слово, длина).
    """
    return list(map(lambda w: (w, len(w)), sequence))

def pick_longest(pairs):
    """
    Возвращает пару с максимальной длиной слова.

    Args:
        pairs: непустой список кортежей (слово, длина).

    Returns:
        Кортеж (слово, длина) с наибольшей длиной.

    Exceptions:
        TypeError: если pairs пуст (reduce без начального значения).
    """
    return reduce(
        lambda best, candidate: candidate if candidate[1] > best[1] else best,
        pairs,
    )

def sum_all_letters(pairs):
    """
    Считает суммарное количество букв.

    Args:
        pairs: список кортежей (слово, длина).

    Returns:
        Сумма длин всех слов (0 для пустого списка).
    """
    return reduce(lambda acc, pair: acc + pair[1], pairs, 0)

def show_pairs(pairs):
    """
    Печатает пары (слово, длина) в табличном виде.

    Args:
        pairs: список кортежей (слово, длина).

    Returns:
        None.
    """
    for word, length in pairs:
        print(f"  {word:<15} → {length}")

if __name__ == "__main__":

    raw_words = collect_words()

    if not raw_words:
        print("Программа завершена.")
        exit()

    print(f"\nИсходный список ({len(raw_words)} слов):")
    print(raw_words)

    long_words = keep_long_words(raw_words, REQUIRED_LENGTH)
    print(f"\nПосле фильтрации (длина >= {REQUIRED_LENGTH}):")
    print(f"Количество слов: {len(long_words)}")

    if long_words:
        print(f"Слова: {long_words}")

        pairs = to_length_pairs(long_words)
        print("\nПары (слово, длина):")
        show_pairs(pairs)

        longest = pick_longest(pairs)
        print("\nСлово с максимальной длиной:")
        print(f"  '{longest[0]}' — {longest[1]} символов")

        total = sum_all_letters(pairs)
        print(f"Суммарное количество букв: {total}")
    else:
        print(f"Нет слов длиной >= {REQUIRED_LENGTH}.")
