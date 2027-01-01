"""
NCM (Nomenclatura Comum do Mercosul), 8 digit codes in force today.

Source: Siscomex.
"""

import json
import re
from datetime import date

from scripts._internals import check_size, fetch, parse_date

SOURCE_URL = "https://portalunico.siscomex.gov.br/classif/api/publico/nomenclatura/download/json?perfil=PUBLICO"
MINIMUM = 10000


def parse_ncm(text: str, today: date) -> list[str]:
    """Return the codes in force, sorted."""
    codes = set()

    for item in json.loads(text)["Nomenclaturas"]:
        if not re.fullmatch(r"[0-9]{4}\.[0-9]{2}\.[0-9]{2}", item["Codigo"]):
            continue

        start = parse_date(item["Data_Inicio"])
        end = parse_date(item["Data_Fim"])

        if start <= today <= end:
            codes.add(item["Codigo"].replace(".", ""))

    return sorted(codes)


def build() -> dict[str, list[str]]:
    codes = parse_ncm(fetch(SOURCE_URL).decode("utf-8"), date.today())
    check_size("ncm", codes, MINIMUM)

    return {"ncm": codes}
