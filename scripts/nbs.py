"""
NBS 2.0 (Nomenclatura Brasileira de Serviços, Intangíveis e outras Operações
que Produzam Variações no Patrimônio), complete codes.

Source: MDIC.
"""

import csv
import re
from io import StringIO

from scripts._internals import check_size, clean, fetch

SOURCE_URL = "https://www.gov.br/mdic/pt-br/images/REPOSITORIO/scs/decos/NBS/NBSa_2-0.csv"
HEADER = ["NBS 2.0", "DESCRIÇÃO"]
MINIMUM = 900


def parse_nbs(text: str) -> dict[str, str]:
    """Return the description of each code, by its 9 digits."""
    header, *rows = csv.reader(StringIO(text, newline=""), delimiter=";")

    if [clean(cell) for cell in header[:2]] != HEADER:
        raise ValueError(f"unexpected header: {header}")

    table = {}

    for row in rows:
        # The chapters, positions and subpositions have fewer digits
        if len(row) < 2 or not re.fullmatch(
            r"[0-9]\.[0-9]{4}\.[0-9]{2}\.[0-9]{2}", row[0].strip()
        ):
            continue

        description = clean(";".join(row[1:]))

        if description:
            table[row[0].strip().replace(".", "")] = description

    return dict(sorted(table.items()))


def build() -> dict[str, dict[str, str]]:
    table = parse_nbs(fetch(SOURCE_URL).decode("cp1252"))
    check_size("nbs", table, MINIMUM)

    return {"nbs": table}
