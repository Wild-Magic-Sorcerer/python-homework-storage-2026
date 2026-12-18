#!/usr/bin/env python3

ENCODE_MAP = {
    'а': '74', 'б': '64', 'в': '93', 'г': '18', 'д': '59', 'е': '72',
    'ё': '8', 'ж': '53', 'з': '6', 'и': '88', 'й': '96', 'к': '30',
    'л': '50', 'м': '19', 'н': '83', 'о': '57', 'п': '45', 'р': '44',
    'с': '89', 'т': '77', 'у': '9', 'ф': '9', 'х': '52', 'ц': '94',
    'ч': '0', 'ш': '11', 'щ': '48', 'ъ': '2', 'ы': '95', 'ь': '63',
    'э': '75', 'ю': '79', 'я': '4'
}

DECODE_MAP = {v: k for k, v in ENCODE_MAP.items()}
SPACE_SYMBOL: str = '/'

if __name__ == '__main__':
    original_text = input("Текст для шифрования: ").lower()
    encoded_result = []
    for sym in original_text:
        if sym in ENCODE_MAP:
            encoded_result.append(ENCODE_MAP[sym])
        elif sym == ' ':
            encoded_result.append(SPACE_SYMBOL)
        else:
            encoded_result.append(sym)

    encoded_string = ' '.join(encoded_result)
    print(f"Зашифровано: {encoded_string}")

    cipher_text = input("\nВведите шифр для дешифровки: ")
    decoded_result = []
    for token in cipher_text.split():
        if token in DECODE_MAP:
            decoded_result.append(DECODE_MAP[token])
        elif token == SPACE_SYMBOL:
            decoded_result.append(' ')
        else:
            decoded_result.append(token)

    print(f"Расшифровано: {''.join(decoded_result)}")
