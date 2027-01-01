"""
Municipalities, with their IBGE code and area code (DDD).

Sources: IBGE, and Anatel for the area codes.
"""

import json
import unicodedata

from brutils.data.enums import UF_CODE
from scripts._internals import check_size, fetch
from scripts.area_code import fetch_area_codes

SOURCE_URL = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"
MINIMUM = 5570


def parse_municipalities(
    text: str, area_codes: dict[str, int]
) -> list[list[str | int]]:
    """
    Return the [code, name, area code] of each municipality, sorted by name,
    an accent only counting between names that are the same without it, and
    then in the order of the states in the UF enum.
    """
    names = {str(item["id"]): item["nome"] for item in json.loads(text)}
    different = names.keys() ^ area_codes.keys()

    if different:
        raise ValueError(
            f"municipalities that only one source has: {sorted(different)}"
        )

    uf_codes = [uf_code.value for uf_code in UF_CODE]

    def sort_key(code: str) -> tuple[str, str, int, str]:
        name = unicodedata.normalize("NFD", names[code].lower())
        plain_name = "".join(c for c in name if not unicodedata.combining(c))

        return plain_name, name, uf_codes.index(code[:2]), code

    return [
        [code, names[code], area_codes[code]]
        for code in sorted(names, key=sort_key)
    ]


def build() -> dict[str, list[list[str | int]]]:
    municipalities = parse_municipalities(
        fetch(SOURCE_URL).decode("utf-8"), fetch_area_codes()
    )
    check_size("municipalities", municipalities, MINIMUM)

    return {"municipalities": municipalities}
