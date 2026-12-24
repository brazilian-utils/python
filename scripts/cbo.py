"""
CBO 2002 (Classificação Brasileira de Ocupações).

Source: Ministério do Trabalho e Emprego, "Estrutura CBO (CSV)", from
https://cbo.mte.gov.br/cbosite/pages/downloads.jsf

The site only serves the archive after a reCAPTCHA, so its occupation table is
kept in scripts/data, byte for byte. To update it, download the archive by
hand, review the new CBO2002 - Ocupacao.csv, copy it over that file and change
SOURCE_SHA256.
"""

import re
from hashlib import sha256
from pathlib import Path

from scripts._internals import check_size

SOURCE_PATH = Path(__file__).parent / "data" / "cbo2002-ocupacao.csv"
SOURCE_SHA256 = (
    "ad775f2f0b662cf1b702a9c610ed168a8dbf3a407fc67c81cc3b012e447f9893"
)
HEADER = "CODIGO;TITULO"
MINIMUM = 2600


def parse_cbo(text: str) -> dict[str, str]:
    """Return the title of each occupation, by its 6 digits."""
    header, *rows = text.splitlines()

    if header.strip() != HEADER:
        raise ValueError(f"unexpected header: {header}")

    table = {}

    for row in rows:
        code, _, title = (part.strip() for part in row.partition(";"))

        if re.fullmatch(r"[0-9]{6}", code) and title:
            table[code] = title

    return dict(sorted(table.items()))


def build() -> dict[str, dict[str, str]]:
    content = SOURCE_PATH.read_bytes()
    digest = sha256(content).hexdigest()

    if digest != SOURCE_SHA256:
        raise ValueError(
            f"{SOURCE_PATH.name} has the SHA-256 {digest}: review the new "
            "file and update SOURCE_SHA256"
        )

    table = parse_cbo(content.decode("cp1252"))
    check_size("cbo", table, MINIMUM)

    return {"cbo": table}
