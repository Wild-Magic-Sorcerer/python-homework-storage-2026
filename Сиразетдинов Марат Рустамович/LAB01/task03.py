import string


def analyze_text(text: str) -> None:
    words_tuple = tuple(text.split())

    unique_words_count = len(set(word.lower() for word in words_tuple))

    vowels_set = set("аеёиоуыэюяaeiouy")
    consonants_set = set("бвгджзйклмнпрстфхцчшщbcdfghjklmnpqrstvwxz")
    punctuation_set = set(string.punctuation)

    vowels_count = 0
    consonants_count = 0
    punctuation_count = 0

    for char in text.lower():
        if char in vowels_set:
            vowels_count += 1
        elif char in consonants_set:
            consonants_count += 1
        elif char in punctuation_set:
            punctuation_count += 1

    print(f"Кортеж слов: {words_tuple}")
    print(f"Количество уникальных слов: {unique_words_count}")
    print(f"Гласных букв: {vowels_count}")
    print(f"Согласных букв: {consonants_count}")
    print(f"Знаков препинания: {punctuation_count}")


if __name__ == "__main__":
    user_input = input("Введите строку слов, разделённых пробелами: ")
    analyze_text(user_input)
