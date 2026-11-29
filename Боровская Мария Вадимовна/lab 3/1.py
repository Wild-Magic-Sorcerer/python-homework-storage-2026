#!/usr/bin/env python3

PROMPT_MESSAGE = "введи целые числа через пробел: "


def classify_number(number: int):
    """
    Классифицирует число с помощью лямбда-функции

    :param number: целое число для классификации
    :return: строка с описанием числа ("positive even", "positive odd", "negative" или "zero")
    """
    classify = lambda n: (
        "zero" if n == 0
        else "positive even" if n > 0 and n % 2 == 0
        else "positive odd" if n > 0
        else "negative"
    )
    return classify(number)


def main():
    """
    Запрашивает числа у пользователя и выводит результат

    :return: None
    """
    raw_str = input(PROMPT_MESSAGE).strip()

    if not raw_str:
        print("пусто. не получилось((")
        return

    numbers = []
    for token in raw_str.split():
        try:
            numbers.append(int(token))
        except ValueError:
            print(f"ошибка: '{token}' не является целым числом. пропущено.")

    if not numbers:
        print("нет ни одного корректного числа. не получилось((")
        return

    for num in numbers:
        print(f"  {num:>4} — {classify_number(num)}")


if __name__ == "__main__":
    print("запуск программы...")
    main()

    print("\n вот так все будет:")
    for n in (10, -5, 0, 7):
        print(f"  {n:>4} — {classify_number(n)}")
