def are_numbers_unique(numbers):
    return len(numbers) == len(set(numbers))


if __name__ == "__main__":
    numbers = list(map(float, input("Введите числа через пробел:").split()))

    if are_numbers_unique(numbers):
        print("Все числа различны")
    else:
        print("Есть повторяющиеся числа")
