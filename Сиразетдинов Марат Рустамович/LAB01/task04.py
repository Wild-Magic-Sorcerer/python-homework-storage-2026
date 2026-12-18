ALPHABET = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"


def text_to_numbers(text):
    result = []
    for char in text.lower():
        if char in ALPHABET:
            result.append(str(ALPHABET.index(char) + 1))
        elif char == " ":
            result.append("-")
    return " ".join(result)


def numbers_to_text(numbers_str):
    result = []
    for item in numbers_str.split():
        if item == "-":
            result.append(" ")
            continue

        if not item.isdigit():
            raise ValueError(f"Ошибка: '{item}' не является целым положительным числом")

        num = int(item)
        if 1 <= num <= len(ALPHABET):
            result.append(ALPHABET[num - 1])
        else:
            raise ValueError(f"Ошибка: число {num} выходит за пределы шифра).")

    return "".join(result)


if __name__ == "__main__":
    choice = input("Выберите режим: 1 - текст в числа, 2 - числа в текст: ").strip()

    if choice == "1":
        user_text = input("Введите текст на русском: ")
        encrypted = text_to_numbers(user_text)
        print("Результат шифрования:", encrypted)

    elif choice == "2":
        user_numbers = input("Введите числа через дефис: ")
        try:
            decrypted = numbers_to_text(user_numbers)
            print("Расшифрованный текст:", decrypted)
        except ValueError as error:
            print(error)

    else:
        print("Неверный выбор режима.")
