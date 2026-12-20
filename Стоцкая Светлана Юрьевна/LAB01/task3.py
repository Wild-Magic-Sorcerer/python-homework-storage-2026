#!/usr/bin/env python3

VOWELS = ("a", "e", "i", "o", "u", "а", "е", "ё", "и", "о", "у", "ы", "э",
          "ю", "я")
PUNCTUATION = ",.!?-:;'\"()"

def words(line):
    """
    Принимает от пользователя строку слов, сохраняет их в кортеж и считает количество уникальных слов, гласных, согласных и знаков препинания.
    :param line: Строка слов, разделённых пробелами.
    :return: None
    """
    punctuation_count = 0
    for element in line:
        if element in PUNCTUATION:
            punctuation_count += 1
    clean_line = line.translate(str.maketrans("", "", PUNCTUATION))
    words_tuple = tuple(clean_line.split())
    line_set = set(words_tuple)
    unique_words = len(line_set)
    print(f"Количество уникальных слов в строке: {unique_words}.")
    vowel_count = 0
    consonant_count = 0
    for letter in line:
        if letter in VOWELS:
            vowel_count += 1
        elif letter.isalpha():
            consonant_count += 1
    print(f"Количество гласных: {vowel_count}, Количество согласных: {consonant_count}, Количество знаков препинания: {punctuation_count}.")

if __name__ == '__main__':
    some_string = input("Введите какую-нибудь строку ")
    words(some_string)
