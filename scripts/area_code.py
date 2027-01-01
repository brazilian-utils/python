"""
Area codes (DDD) and the states of each one.

Source: Anatel, Códigos Nacionais of the municipalities.
"""

import csv
import re
from collections import Counter
from io import BytesIO, StringIO
from zipfile import ZipFile

from brutils.data.enums import UF, UF_CODE
from scripts._internals import check_size, fetch

SOURCE_URL = "https://www.anatel.gov.br/dadosabertos/paineis_de_dados/areastarifarias/pgcn.zip"
FILE = "Codigos_Nacionais.csv"
SIZE = 67
MINIMUM_MUNICIPALITIES = 5570

BRASILIA = "5300108"


def parse_area_codes(text: str) -> dict[str, int]:
    """Return the area code of each municipality, by its IBGE code."""
    area_codes: dict[str, int] = {}

    for row in csv.DictReader(StringIO(text, newline=""), delimiter=";"):
        # The previous area codes of a municipality are also in the file
        if row["VIGENTE"] != "Sim":
            continue

        code, uf, area_code = row["CO_MUNICIPIO"], row["SG_UF"], row["CN"]

        if (
            not re.fullmatch(r"[0-9]{7}", code)
            or uf not in UF.names
            or UF_CODE[uf].value != code[:2]
            or not re.fullmatch(r"[1-9]{2}", area_code)
            or code in area_codes
        ):
            raise ValueError(f"unexpected row: {row}")

        area_codes[code] = int(area_code)

    return area_codes


def group_states(area_codes: dict[str, int]) -> dict[str, list[str]]:
    """
    Return the states of each area code. The first one is the one with more
    municipalities, except that 61 is the area code of Brasília.
    """
    ufs = {UF_CODE[uf].value: uf for uf in UF.names}
    states: dict[int, Counter[str]] = {}

    for code, area_code in sorted(area_codes.items()):
        states.setdefault(area_code, Counter())[ufs[code[:2]]] += 1

    states[area_codes[BRASILIA]]["DF"] = len(area_codes)

    return {
        str(area_code): [uf for uf, _ in states[area_code].most_common()]
        for area_code in sorted(states)
    }


def fetch_area_codes() -> dict[str, int]:
    """Download the area code of each municipality."""
    with ZipFile(BytesIO(fetch(SOURCE_URL))) as files:
        # The file can be in a folder
        name = next(
            (name for name in files.namelist() if name.endswith(FILE)), None
        )

        if name is None:
            raise ValueError(f"the archive has no {FILE}")

        area_codes = parse_area_codes(files.read(name).decode("utf-8-sig"))

    check_size("area codes", area_codes, MINIMUM_MUNICIPALITIES)

    return area_codes


def build() -> dict[str, dict[str, list[str]]]:
    states = group_states(fetch_area_codes())
    check_size("area_codes", states, SIZE)

    return {"area_codes": states}
