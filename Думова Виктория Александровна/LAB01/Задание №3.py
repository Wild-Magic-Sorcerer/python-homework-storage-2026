#!/usr/bin/env python3
import string

GLAS = set('уеыаоэяию')
SOGLAS = set('йцкнгшщзхфвпрлджчсмтб')
EXTRA_PUNCT: str = '.,!?;:-'

if __name__ == '__main__':
    raw_text = input("Введите текст: ").lower()

    words = tuple(raw_text.split())
    unique_words = set(words)

    count_glas = 0
    count_soglas = 0
    count_punct = 0

    for char in raw_text:
        if char in GLAS:
            count_glas += 1
        elif char in SOGLAS:
            count_soglas += 1
        elif char in string.punctuation + EXTRA_PUNCT:
            count_punct += 1

    print(f"\nУникальных слов: {len(unique_words)}")
    print(f"Гласных: {count_glas}")
    print(f"Согласных: {count_soglas}")
    print(f"Знаков препинания: {count_punct}")
