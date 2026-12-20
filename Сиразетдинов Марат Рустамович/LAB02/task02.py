def sort_numbers(numbers, reverse=False):
    """
    Сортирует список чисел по возрастанию или убыванию

    :param numbers: Список чисел для сортировки
    :param reverse: Сортировки по убыванию
    :return: Новый отсортированный список чисел
    """
    sorted_list = list(numbers)
    sorted_list.sort(reverse=reverse)
    return sorted_list


if __name__ == "__main__":
    user_input = input("Введите числа через пробел:\n")
    numbers = [float(x) for x in user_input.split()]

    choice = input("Выберите режим: 1 - По возрастанию, 2 - По убыванию: ").strip()

    match choice:
        case "1":
            result = sort_numbers(numbers, reverse=False)
            print(result)
        case "2":
            result = sort_numbers(numbers, reverse=True)
            print(result)
        case _:
            print("Неверный ввод")
