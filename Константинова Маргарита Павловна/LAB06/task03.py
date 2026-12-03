#!/usr/bin/env python3

import argparse
import re
from datetime import date
from pathlib import Path
from typing import Final

PATTERN_FORMATA_DATY: Final[re.Pattern[str]] = re.compile(r"\d{4}-\d{2}-\d{2}")
KODIROVKA_FAILOV: Final[str] = "utf-8"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = (
    "Отбирает из лог-файла строки за указанную дату."
)
EPILOG_SPRAVKI: Final[str] = (
    "Дата строго в формате YYYY-MM-DD: машина времени понимает только его."
)
STROKA_HODA_RABOTY: Final[str] = (
    "Листаю лог назад во времени, держитесь крепче..."
)


class ArgumentyPoiskaPoDate(argparse.Namespace):
    """Типизированный набор аргументов командной строки."""

    data: str
    vkhodnoi_fail: Path
    vykhodnoi_fail: Path | None


def proverit_datu(tekst_daty: str) -> str:
    """Проверяет, что дата записана как YYYY-MM-DD и существует в календаре."""
    if PATTERN_FORMATA_DATY.fullmatch(tekst_daty) is None:
        raise argparse.ArgumentTypeError(
            "дата должна быть в формате YYYY-MM-DD, "
            f"а вы ввели: {tekst_daty}, "
            "по такому календарю программа жить отказывается"
        )
    try:
        date.fromisoformat(tekst_daty)
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"даты {tekst_daty} не бывает в календаре, "
            "формат правильный, а вот день выдуманный"
        ) from None
    return tekst_daty


def otobrat_stroki_za_datu(tekst_loga: str, nuzhnaya_data: str) -> list[str]:
    """Возвращает строки лога, в которых встречается указанная дата."""
    pattern_daty = re.compile(rf"(?<!\d){re.escape(nuzhnaya_data)}(?!\d)")
    return [
        stroka
        for stroka in tekst_loga.splitlines()
        if pattern_daty.search(stroka)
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
        "data",
        type=proverit_datu,
        metavar="YYYY-MM-DD",
        help="дата, строки за которую нужно найти",
    )
    parser.add_argument(
        "--vkhodnoi-fail",
        type=Path,
        required=True,
        help="лог-файл, в котором ищутся строки",
    )
    parser.add_argument(
        "--vykhodnoi-fail",
        type=Path,
        help="файл для найденных строк, без него вывод идет в терминал",
    )
    argumenty = parser.parse_args(namespace=ArgumentyPoiskaPoDate())
    if not argumenty.vkhodnoi_fail.is_file():
        parser.error(
            f"лог-файл не найден: {argumenty.vkhodnoi_fail}, "
            "у этой истории даже нет летописи"
        )
    if (
        argumenty.vykhodnoi_fail is not None
        and not argumenty.vykhodnoi_fail.parent.is_dir()
    ):
        parser.error(
            f"папки {argumenty.vykhodnoi_fail.parent} не существует, "
            "архив для найденных строк еще не построили"
        )
    print(STROKA_HODA_RABOTY)
    naidennye_stroki = otobrat_stroki_za_datu(
        argumenty.vkhodnoi_fail.read_text(encoding=KODIROVKA_FAILOV),
        argumenty.data,
    )
    if argumenty.vykhodnoi_fail is None:
        for stroka_vyvoda in naidennye_stroki:
            print(stroka_vyvoda)
    else:
        zapisat_stroki(argumenty.vykhodnoi_fail, naidennye_stroki)
        print(f"Строки записаны в файл {argumenty.vykhodnoi_fail}.")
    print(f"Найдено строк за {argumenty.data}: {len(naidennye_stroki)}")
