#!/usr/bin/env python3

import argparse
import re
from pathlib import Path
from typing import Final

KODIROVKA_FAILOV: Final[str] = "utf-8"
KONETS_STROKI: Final[str] = "\n"
OPISANIE_PROGRAMMY: Final[str] = (
    "Ищет в файле все совпадения с регулярным выражением."
)
EPILOG_SPRAVKI: Final[str] = (
    "Паттерн лучше брать в кавычки, иначе терминал съест половину скобок."
)
STROKA_HODA_RABOTY: Final[str] = (
    "Запускаю регулярку, надеюсь, она не жадная..."
)


class ArgumentyPoiskaPoPatternu(argparse.Namespace):
    """Типизированный набор аргументов командной строки."""

    pattern: re.Pattern[str]
    vkhodnoi_fail: Path
    vykhodnoi_fail: Path | None


def skompilirovat_pattern(tekst_patterna: str) -> re.Pattern[str]:
    """Компилирует регулярное выражение, сообщая об ошибке в нем."""
    try:
        return re.compile(tekst_patterna)
    except re.error as oshibka_patterna:
        raise argparse.ArgumentTypeError(
            f"регулярное выражение '{tekst_patterna}' сломано: "
            f"{oshibka_patterna}, даже регулярка не понимает, что вы имели "
            "в виду"
        ) from None


def naiti_sovpadeniya(
    tekst_faila: str, regulyarnoe_vyrazhenie: re.Pattern[str]
) -> list[str]:
    """Возвращает все непустые совпадения с выражением целиком."""
    return [
        sovpadenie.group()
        for sovpadenie in regulyarnoe_vyrazhenie.finditer(tekst_faila)
        if sovpadenie.group()
    ]


def zapisat_sovpadeniya(
    put_vyvoda: Path, spisok_sovpadenii: list[str]
) -> None:
    """Записывает совпадения в файл по одному в строке."""
    put_vyvoda.write_text(
        "".join(f"{zapis}{KONETS_STROKI}" for zapis in spisok_sovpadenii),
        encoding=KODIROVKA_FAILOV,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description=OPISANIE_PROGRAMMY,
        epilog=EPILOG_SPRAVKI,
    )
    parser.add_argument(
        "pattern",
        type=skompilirovat_pattern,
        metavar="PATTERN",
        help="регулярное выражение для поиска",
    )
    parser.add_argument(
        "--vkhodnoi-fail",
        type=Path,
        required=True,
        help="файл, в котором ищутся совпадения",
    )
    parser.add_argument(
        "--vykhodnoi-fail",
        type=Path,
        help="файл для найденных совпадений, без него вывод идет в терминал",
    )
    argumenty = parser.parse_args(namespace=ArgumentyPoiskaPoPatternu())
    if not argumenty.vkhodnoi_fail.is_file():
        parser.error(
            f"входной файл не найден: {argumenty.vkhodnoi_fail}, "
            "регулярка без текста как сыщик без улик"
        )
    if (
        argumenty.vykhodnoi_fail is not None
        and not argumenty.vykhodnoi_fail.parent.is_dir()
    ):
        parser.error(
            f"папки {argumenty.vykhodnoi_fail.parent} не существует, "
            "совпадениям негде переночевать"
        )
    print(STROKA_HODA_RABOTY)
    naidennye_sovpadeniya = naiti_sovpadeniya(
        argumenty.vkhodnoi_fail.read_text(encoding=KODIROVKA_FAILOV),
        argumenty.pattern,
    )
    if argumenty.vykhodnoi_fail is None:
        for sovpadenie_vyvoda in naidennye_sovpadeniya:
            print(sovpadenie_vyvoda)
    else:
        zapisat_sovpadeniya(argumenty.vykhodnoi_fail, naidennye_sovpadeniya)
        print(f"Совпадения записаны в файл {argumenty.vykhodnoi_fail}.")
    print(f"Найдено совпадений: {len(naidennye_sovpadeniya)}")
