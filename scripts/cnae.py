"""
CNAE (Classificação Nacional de Atividades Econômicas), subclasses.

Source: IBGE/CONCLA.
"""

import json
import re

from scripts._internals import check_size, fetch

SOURCE_URL = "https://servicodados.ibge.gov.br/api/v2/cnae/subclasses"
MINIMUM = 1300


def parse_cnae(text: str) -> dict[str, str]:
    """Return the description of each subclass, by its 7 digits."""
    return dict(
        sorted(
            (item["id"], item["descricao"])
            for item in json.loads(text)
            if re.fullmatch(r"[0-9]{7}", item["id"])
        )
    )


def build() -> dict[str, dict[str, str]]:
    table = parse_cnae(fetch(SOURCE_URL).decode("utf-8"))
    check_size("cnae", table, MINIMUM)

    return {"cnae": table}
