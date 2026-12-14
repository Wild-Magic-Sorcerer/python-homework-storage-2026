#!/usr/bin/env python3

LOW_DISCOUNT = 0
HIGH_DISCOUNT = 100
EXIT_TOKENS = ("стоп", "stop", "")

BASIC_CATALOG = [
    {"name": "Laptop",   "price": 89990, "discount": 10},
    {"name": "Mouse",    "price":  2490, "discount": 15},
    {"name": "Keyboard", "price":  5490, "discount":  0},
    {"name": "Monitor",  "price": 27990, "discount": 25},
]

def confirm_action(question):
    """
    Спрашивает пользователя и ждёт ответ 'да'/'yes' или 'нет'/'no'.

    Args:
        question: текст вопроса.

    Returns:
        True для утвердительного ответа, False для отрицательного.
    """
    while True:
        reply = input(question).strip().lower()
        if reply in ("да", "yes"):
            return True
        if reply in ("нет", "no"):
            return False
        print("  Ответ должен быть 'да' или 'нет'.")

def read_non_negative(prompt, fail_msg):
    """
    Читает целое неотрицательное число, повторяя запрос при ошибке.

    Args:
        prompt: приглашение ко вводу.
        fail_msg: сообщение при невалидном вводе.

    Returns:
        Целое число >= 0.
    """
    while True:
        raw = input(prompt).strip()
        try:
            number = int(raw)
        except ValueError:
            print(f"  {fail_msg} (нужно целое число).")
            continue
        if number < 0:
            print(f"  {fail_msg} (отрицательное не подходит).")
            continue
        return number

def read_percentage():
    """
    Читает скидку в процентах в допустимых пределах.

    Args:
        нет.

    Returns:
        Целое число от LOW_DISCOUNT до HIGH_DISCOUNT включительно.
    """
    while True:
        raw = input(
            f"Скидка, % ({LOW_DISCOUNT}–{HIGH_DISCOUNT}): "
        ).strip()
        try:
            percent = int(raw)
        except ValueError:
            print("  Не целое число, попробуйте снова.")
            continue
        if not (LOW_DISCOUNT <= percent <= HIGH_DISCOUNT):
            print(
                f"  Допустимый диапазон: "
                f"{LOW_DISCOUNT}–{HIGH_DISCOUNT}."
            )
            continue
        return percent

def collect_items():
    """
    Интерактивно собирает список товаров.

    Ввод прерывается, если в поле названия введено стоп-слово.

    Args:
        нет.

    Returns:
        Список словарей {'name': str, 'price': int, 'discount': int}.
    """
    items = []
    print("\nДля завершения введите 'стоп' в поле названия.\n")

    while True:
        title = input("Название: ").strip()
        if title.lower() in EXIT_TOKENS:
            break

        cost = read_non_negative("Цена (целое число): ", "Неверная цена")
        percent = read_percentage()

        items.append({"name": title, "price": cost, "discount": percent})
        print()

    return items

def enrich_with_final_price(catalog):
    """
    Создаёт копии словарей с добавленным полем 'final_price'.

    Исходные словари не модифицируются.

    Args:
        catalog: список словарей с ключами 'price' и 'discount'.

    Returns:
        Новый список словарей с добавленным ключом 'final_price'.
    """
    return list(map(
        lambda item: {
            **item,
            "final_price": item["price"] * (100 - item["discount"]) / 100,
        },
        catalog,
    ))

def show_catalog(catalog):
    """
    Печатает каталог, отсортированный по возрастанию 'final_price'.

    Args:
        catalog: список словарей с 'name', 'price', 'discount', 'final_price'.

    Returns:
        None.
    """
    ordered = sorted(catalog, key=lambda item: item["final_price"])

    header = f"{'Товар':<14}{'Цена':>9}{'Скидка':>8}{'Итог':>11}"
    print(header)
    print("-" * len(header))
    for item in ordered:
        print(
            f"{item['name']:<14}"
            f"{item['price']:>9}"
            f"{item['discount']:>7}%"
            f"{item['final_price']:>11.2f}"
        )

if __name__ == "__main__":

    catalog = []

    if confirm_action("Сформировать свой список товаров? (да/нет): "):
        catalog = collect_items()

    if not catalog:
        print("Список пуст — берём стандартный набор.\n")
        catalog = BASIC_CATALOG

    enriched = enrich_with_final_price(catalog)
    show_catalog(enriched)

    input("\nНажмите Enter для выхода.")
