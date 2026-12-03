#!/usr/bin/env python3

def classify_number(value):
    """
    Классифицирует целое число по знаку и чётности.

    Args:
        value: целое число для классификации.

    Returns:
        Строка 'zero', 'positive even', 'positive odd' или 'negative'.

    Exceptions:
        TypeError: если value не является целым числом (bool тоже отвергается).
    """
    if not isinstance(value, int) or isinstance(value, bool):
        raise TypeError("value должно быть целым числом")

    classify = lambda x: (
        "zero" if x == 0
        else "positive even" if x > 0 and x % 2 == 0
        else "positive odd" if x > 0
        else "negative"
    )
    return classify(value)

def parse_numbers(raw):
    """
    Превращает строку в список целых чисел, пропуская невалидные куски.

    Args:
        raw: строка с числами, разделёнными пробелами.

    Returns:
        Список целых чисел.
    """
    parsed = []
    for chunk in raw.split():
        try:
            parsed.append(int(chunk))
        except ValueError:
            print(f"'{chunk}' не является целым числом — пропущено.")
    return parsed

if __name__ == "__main__":

    raw_input_line = input("Введите целые числа через пробел: ")
    numbers = parse_numbers(raw_input_line)

    if not numbers:
        print("Список чисел пуст.")
    else:
        print("\nЧисло — результат:")
        for number in numbers:
            print(f"{number:>5} — {classify_number(number)}")
