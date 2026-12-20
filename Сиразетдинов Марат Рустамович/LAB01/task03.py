import string

VOWELS = "аеёиоуыэюяaeiouy"
CONSONANTS = "бвгджзйклмнпрстфхцчшщbcdfghjklmnpqrstvwxz"
PUNCTUATION = string.punctuation


def analyze_text(text):
    """
    Анализирует переданный текст и выводит статистику по словам и символам.

    :param text: Входная строка для анализа
    :return: None
    """
    words_tuple = tuple(text.split())
    unique_words_count = len(set(word.lower() for word in words_tuple))

    vowels_count = 0
    consonants_count = 0
    punctuation_count = 0

    for char in text.lower():
        if char in VOWELS:
            vowels_count += 1
        elif char in CONSONANTS:
            consonants_count += 1
        elif char in PUNCTUATION:
            punctuation_count += 1

    print(f"Кортеж слов: {words_tuple}")
    print(f"Количество уникальных слов: {unique_words_count}")
    print(f"Гласных букв: {vowels_count}")
    print(f"Согласных букв: {consonants_count}")
    print(f"Знаков препинания: {punctuation_count}")


if __name__ == "__main__":
    user_input = input("Введите строку слов, разделённых пробелами: ")
    analyze_text(user_input)
