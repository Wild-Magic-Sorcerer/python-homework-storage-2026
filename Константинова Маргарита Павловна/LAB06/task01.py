#!/usr/bin/env python3

import argparse
import re
from pathlib import Path
from typing import Final

PATTERN_EMAIL: Final[re.Pattern[str]] = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)
KODIROVKA_FAILOV: Final[str] = "utf-8"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = "Находит в текстовом файле все email-адреса."
EPILOG_SPRAVKI: Final[str] = (
    "Спам-рассылкам программа найденные адреса не продает, честное слово."
)
STROKA_HODA_RABOTY: Final[str] = (
    "Ищу собачек @ в тексте, почтальоны уже выстраиваются в очередь..."
)


class ArgumentyPoiskaPochty(argparse.Namespace):
    """Типизированный набор аргументов командной строки."""

    vkhodnoi_fail: Path
    vykhodnoi_fail: Path | None


def naiti_adresa(tekst_faila: str) -> list[str]:
    """Возвращает все email-адреса из текста в порядке появления."""
    return PATTERN_EMAIL.findall(tekst_faila)


def zapisat_adresa(put_vyvoda: Path, spisok_adresov: list[str]) -> None:
    """Записывает адреса в файл по одному в строке."""
    put_vyvoda.write_text(
        "".join(f"{adres}{KONETS_STROKI}" for adres in spisok_adresov),
        encoding=KODIROVKA_FAILOV,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=OPISANIE_PROGRAMMY,
        epilog=EPILOG_SPRAVKI,
    )
    parser.add_argument(
        "--vkhodnoi-fail",
        type=Path,
        required=True,
        help="текстовый файл, в котором ищутся email-адреса",
    )
    parser.add_argument(
        "--vykhodnoi-fail",
        type=Path,
        help="файл для найденных адресов, без него вывод идет в терминал",
    )
    argumenty = parser.parse_args(namespace=ArgumentyPoiskaPochty())
    if not argumenty.vkhodnoi_fail.is_file():
        parser.error(
            f"входной файл не найден: {argumenty.vkhodnoi_fail}, "
            "искать почту в несуществующем файле все равно что ждать "
            "письмо от Деда Мороза"
        )
    if (
        argumenty.vykhodnoi_fail is not None
        and not argumenty.vykhodnoi_fail.parent.is_dir()
    ):
        parser.error(
            f"папки {argumenty.vykhodnoi_fail.parent} не существует, "
            "складывать адреса программе некуда"
        )
    print(STROKA_HODA_RABOTY)
    naidennye_adresa = naiti_adresa(
        argumenty.vkhodnoi_fail.read_text(encoding=KODIROVKA_FAILOV)
    )
    if argumenty.vykhodnoi_fail is None:
        for adres_vyvoda in naidennye_adresa:
            print(adres_vyvoda)
    else:
        zapisat_adresa(argumenty.vykhodnoi_fail, naidennye_adresa)
        print(f"Адреса записаны в файл {argumenty.vykhodnoi_fail}.")
    print(f"Найдено email-адресов: {len(naidennye_adresa)}")
