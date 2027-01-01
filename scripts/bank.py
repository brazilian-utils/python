"""
Banks that take part in the STR (Sistema de Transferência de Reservas) and have
a compensation code (COMPE).

Source: Banco Central do Brasil.
"""

import csv
import re
from io import StringIO

from scripts._internals import check_size, fetch

SOURCE_URL = "https://www.bcb.gov.br/content/estabilidadefinanceira/str1/ParticipantesSTR.csv"
MINIMUM = 400


def parse_banks(text: str) -> list[list[str]]:
    """Return the [code, ISPB, name] of each bank, sorted by code."""
    header, *rows = csv.reader(StringIO(text, newline=""))

    if header[0].strip() != "ISPB" or len(header) < 6:
        raise ValueError(f"unexpected header: {header}")

    banks = {}

    for row in rows:
        if len(row) < 6:
            continue

        ispb, code, name = row[0].strip(), row[2].strip(), row[5].strip()

        # The participants without a code have "n/a"
        if not re.fullmatch(r"[0-9]{1,3}", code) or int(code) == 0:
            continue

        if not re.fullmatch(r"[0-9A-Z]{8}", ispb) or not name:
            raise ValueError(f"unexpected row: {row}")

        banks[code.zfill(3)] = [code.zfill(3), ispb, name]

    return [banks[code] for code in sorted(banks)]


def build() -> dict[str, list[list[str]]]:
    banks = parse_banks(fetch(SOURCE_URL).decode("utf-8-sig"))
    check_size("banks", banks, MINIMUM)

    return {"banks": banks}
