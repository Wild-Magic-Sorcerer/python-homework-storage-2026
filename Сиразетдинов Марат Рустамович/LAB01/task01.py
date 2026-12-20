def are_numbers_unique(numbers):
    """
    Проверяет, являются ли все числа в списке уникальными.

    :param numbers: Список чисел для проверки
    :return: True, если все числа различны, иначе False
    """
    return len(numbers) == len(set(numbers))


if __name__ == "__main__":
    numbers = list(
        map(float, input("Введите числа через пробел: ").split())
    )

    if are_numbers_unique(numbers):
        print("Все числа различны")
    else:
        print("Есть повторяющиеся числа")
