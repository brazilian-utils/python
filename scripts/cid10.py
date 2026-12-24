"""
CID-10 (Classificação Estatística Internacional de Doenças e Problemas
Relacionados à Saúde), categories and subcategories.

Source: DATASUS, CID-10 V2008. Its server has no HTTPS, so the archive is only
accepted with the SHA-256 of the reviewed one. To update it, review the new
archive and change SOURCE_SHA256.
"""

import re
from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile

from scripts._internals import check_size, fetch

SOURCE_URL = "http://www2.datasus.gov.br/cid10/V2008/downloads/CID10CSV.zip"
SOURCE_SHA256 = (
    "84f23809275575f751255048064bbb244b0de33fd5987ab98df0f98e5f5d2c95"
)
MINIMUM = 14000

# File: column of the code
FILES = {
    "CID-10-CATEGORIAS.CSV": "CAT",
    "CID-10-SUBCATEGORIAS.CSV": "SUBCAT",
}

# Codes opened after V2008, from the CID-10 table of the SIM (Sistema de
# Informações sobre Mortalidade), also of DATASUS:
# ftp://ftp.datasus.gov.br/dissemin/publicos/SIM/CID10/TABELAS/CID10.DBF
ADDITIONS = {
    "U07": "Uso emergencial do U07",
    "U070": "Doença por cigarro eletrônico",
    "U071": "Infecção pelo novo Coronavírus (COVID-19)",
    "U072": "COVID-19, vírus não identificado",
}


def parse_csv(text: str, code_column: str) -> dict[str, str]:
    """Return the description of each code of one of the files."""
    # There are no quoted fields: a quote is part of the description
    header, *rows = (line.split(";") for line in text.splitlines())
    code_index = header.index(code_column)
    description_index = header.index("DESCRICAO")
    table = {}

    for row in rows:
        if len(row) <= max(code_index, description_index):
            continue

        code = row[code_index].strip()
        description = row[description_index].strip()

        if re.fullmatch(r"[A-Z][0-9]{2,3}", code) and description:
            table[code] = description

    return table


def parse_cid10(archive: bytes) -> dict[str, str]:
    """Return the description of each code, without the dot."""
    table: dict[str, str] = {}

    with ZipFile(BytesIO(archive)) as files:
        for name, code_column in FILES.items():
            text = files.read(name).decode("cp1252")
            table.update(parse_csv(text, code_column))

    if ADDITIONS.keys() & table.keys():
        raise ValueError("the source already has the codes of ADDITIONS")

    return dict(sorted({**table, **ADDITIONS}.items()))


def build() -> dict[str, dict[str, str]]:
    archive = fetch(SOURCE_URL)
    digest = sha256(archive).hexdigest()

    if digest != SOURCE_SHA256:
        raise ValueError(
            f"the archive has the SHA-256 {digest}: review it and update "
            "SOURCE_SHA256"
        )

    table = parse_cid10(archive)
    check_size("cid10", table, MINIMUM)

    return {"cid10": table}
