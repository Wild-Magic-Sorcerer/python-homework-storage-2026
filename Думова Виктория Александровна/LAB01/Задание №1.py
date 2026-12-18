#!/usr/bin/env python3

SPLIT_SYMBOL: str = ','

def check_uniqueness(sequence: list) -> bool:
    """
    Проверяет, все ли элементы последовательности различны.

    Args:
        sequence (list): Список элементов для проверки.

    Returns:
        bool: True, если все элементы уникальны, иначе False.

    Exceptions:
        None
    """
    return len(set(sequence)) == len(sequence)

if __name__ == '__main__':
    user_string: str = input(f'Введите числа через запятую (для тех кто забыл "{SPLIT_SYMBOL}"): ')
    elements: list = [item.strip() for item in user_string.split(SPLIT_SYMBOL)]
    is_valid: bool = True
    for item in elements:
        try:
            float(item)
        except ValueError:
            print(f'Ошибка: "{item}" — это не число. Вводите только цифры!')
            is_valid = False
    if is_valid:
        if check_uniqueness(elements):
            print('Ура! Все введенные числа уникальны!')
        else:
            print('Какая досада, обнаружены дубликаты. Попробуйте еще раз)')
    else:
        print('Из-за ошибки ввода проверка не может быть выполнена.')
        
