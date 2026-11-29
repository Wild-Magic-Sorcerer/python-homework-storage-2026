#!/usr/bin/env python3

DEFAULT_PRODUCTS = [
    {"name": "Laptop", "price": 89990, "discount": 10},
    {"name": "Mouse", "price": 2490, "discount": 15},
    {"name": "Keyboard", "price": 5490, "discount": 0},
    {"name": "Monitor", "price": 27990, "discount": 25},
]


def enrich_products(products: list) -> list:
    """
    Добавляет поле final_price к каждому товару

    :param products: список словарей с товарами
    :return: новый список словарей с добавленным полем final_price
    """
    
    add_final = lambda p: {
        **p,
        "final_price": round(p["price"] * (100 - p["discount"]) / 100, 2)
    }
    return list(map(add_final, products))


def merge_sort(items: list) -> list:
    """
    Сортирует список словарей 
    :param items: список словарей для сортировки
    :return: новый отсортированный список
    """
    if len(items) <= 1:
        return items

    mid = len(items) // 2
    left_half = merge_sort(items[:mid])
    right_half = merge_sort(items[mid:])

    return merge(left_half, right_half)


def merge(left: list, right: list) -> list:
    """
    Сливает два отсортированных списка в один

    :param left: левая половина списка
    :param right: правая половина списка
    :return: объединенный отсортированный список
    """
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i]["final_price"] <= right[j]["final_price"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    print("Введите товары в формате: Название Цена Скидка (через пробел).")
    print("Для завершения ввода оставьте строку пустой и нажмите Enter.")

    user_products = []
    while True:
        raw = input("Товар: ").strip()
        if not raw:
            break
        try:
            name, price_str, discount_str = raw.rsplit(maxsplit=2)
            price = float(price_str)
            discount = float(discount_str)
            user_products.append({"name": name, "price": price, "discount": discount})
        except ValueError:
            print("Ошибка формата. Введите: Название Цена Скидка")

    if not user_products:
        print("\nВы ничего не ввели. Используем товары по умолчанию.")
        products = DEFAULT_PRODUCTS
    else:
        products = user_products

    print("\nИсходный список:")
    for item in products:
        print(item)

    enriched = enrich_products(products)

    print("\nИтоговый список (до сортировки):")
    for item in enriched:
        print(item)

    sorted_items = merge_sort(enriched)

    print("\nОтсортированный список (по возрастанию final_price):")
    for item in sorted_items:
        print(item)
