def fact_rec(n):
    """
    Вычисляет факториал числа с помощью рекурсии.

    :param n: Целое неотрицательное число
    :return: Факториал числа n
    """
    if n <= 1:
        return 1
    return n * fact_rec(n - 1)


def fact_iter(n):
    """
    Вычисляет факториал числа с помощью итеративного метода.

    :param n: Целое неотрицательное число
    :return: Факториал числа n
    """
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    while True:
        user_input = input("Введите целое неотрицательное число: ").strip()

        try:
            n = int(user_input)
            if n < 0:
                raise ValueError("Число должно быть неотрицательным!")
            break
        except ValueError as error:
            print(error)

    result_rec = fact_rec(n)
    result_iter = fact_iter(n)

    print(f"Рекурсивный метод: {result_rec}")
    print(f"Итеративный метод: {result_iter}")
