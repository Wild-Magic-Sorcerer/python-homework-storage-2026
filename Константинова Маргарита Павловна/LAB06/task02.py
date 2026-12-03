#!/usr/bin/env python3

import argparse
import re
from pathlib import Path
from typing import Final

PATTERN_ODNOGO_SLOVA: Final[re.Pattern[str]] = re.compile(r"\S+")
KODIROVKA_FAILOV: Final[str] = "utf-8"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = (
    "Находит в файле строки, в которых встречается слово."
)
EPILOG_SPRAVKI: Final[str] = (
    "Регистр не важен: КОТ, кот и КоТ для программы одно и то же животное."
)
STROKA_HODA_RABOTY: Final[str] = (
    "Читаю файл с лупой в руке, слово от меня не спрячется..."
)


class ArgumentyPoiskaSlova(argparse.Namespace):
    """Типизированный набор аргументов командной строки."""

    slovo: str
    vkhodnoi_fail: Path
    vykhodnoi_fail: Path | None


def proverit_slovo(tekst_slova: str) -> str:
    """Проверяет, что передано ровно одно слово без пробелов."""
    if PATTERN_ODNOGO_SLOVA.fullmatch(tekst_slova) is None:
        raise argparse.ArgumentTypeError(
            "нужно ровно одно слово без пробелов, "
            f"а вы ввели: '{tekst_slova}', "
            "программа ищет слова, а не целые сочинения"
        )
    return tekst_slova


def otobrat_stroki_so_slovom(
    tekst_faila: str, iskomoe_slovo: str
) -> list[str]:
    """Возвращает строки, где слово стоит целиком, без учета регистра."""
    pattern_slova = re.compile(
        rf"(?<!\w){re.escape(iskomoe_slovo)}(?!\w)", re.IGNORECASE
    )
    return [
        stroka
        for stroka in tekst_faila.splitlines()
        if pattern_slova.search(stroka)
    ]


def zapisat_stroki(put_vyvoda: Path, spisok_strok: list[str]) -> None:
    """Записывает строки в файл, каждую с новой строки."""
    put_vyvoda.write_text(
        "".join(f"{zapis}{KONETS_STROKI}" for zapis in spisok_strok),
        encoding=KODIROVKA_FAILOV,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=OPISANIE_PROGRAMMY,
        epilog=EPILOG_SPRAVKI,
    )
    parser.add_argument(
        "slovo",
        type=proverit_slovo,
        help="слово, которое ищется в файле",
    )
    parser.add_argument(
        "--vkhodnoi-fail",
        type=Path,
        required=True,
        help="файл, в котором ищется слово",
    )
    parser.add_argument(
        "--vykhodnoi-fail",
        type=Path,
        help="файл для найденных строк, без него вывод идет в терминал",
    )
    argumenty = parser.parse_args(namespace=ArgumentyPoiskaSlova())
    if not argumenty.vkhodnoi_fail.is_file():
        parser.error(
            f"входной файл не найден: {argumenty.vkhodnoi_fail}, "
            "в пустоте слова не водятся"
        )
    if (
        argumenty.vykhodnoi_fail is not None
        and not argumenty.vykhodnoi_fail.parent.is_dir()
    ):
        parser.error(
            f"папки {argumenty.vykhodnoi_fail.parent} не существует, "
            "найденные строки останутся бездомными"
        )
    print(STROKA_HODA_RABOTY)
    naidennye_stroki = otobrat_stroki_so_slovom(
        argumenty.vkhodnoi_fail.read_text(encoding=KODIROVKA_FAILOV),
        argumenty.slovo,
    )
    if argumenty.vykhodnoi_fail is None:
        for stroka_vyvoda in naidennye_stroki:
            print(stroka_vyvoda)
    else:
        zapisat_stroki(argumenty.vykhodnoi_fail, naidennye_stroki)
        print(f"Строки записаны в файл {argumenty.vykhodnoi_fail}.")
    print(
        f"Найдено строк со словом '{argumenty.slovo}': {len(naidennye_stroki)}"
    )
