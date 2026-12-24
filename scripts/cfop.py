"""
CFOP (Código Fiscal de Operações e Prestações).

Source: CONFAZ, Anexo II of the Convênio SINIEF s/nº of 1970, consolidated.
"""

import re

from scripts._internals import check_size, fetch, strip_tags

SOURCE_URL = "https://www.confaz.fazenda.gov.br/legislacao/ajustes/sinief/cfop_cvsn_1-6.24"
MINIMUM = 600

# Previous wordings and notes have other classes
CURRENT_TEXT_RE = re.compile(r'<p class="A5-1TextoAcordo">([^<]*)</p>')
CODE_RE = re.compile(r"([0-9])\.([0-9]{3})\s*[-–]\s*(.+)")

# Groups and subgroups, as 1.100, say "neste grupo" instead
BODY = "Classificam-se neste código"


def parse_cfop(html: str) -> dict[str, str]:
    """Return the description of each code, by its 4 digits."""
    paragraphs = [strip_tags(text) for text in CURRENT_TEXT_RE.findall(html)]
    table = {}

    for paragraph, following in zip(paragraphs, [*paragraphs[1:], ""]):
        match = CODE_RE.fullmatch(paragraph)

        if match is None:
            continue

        # Some paragraphs have the code and the body together
        description, body, _ = match[3].partition(BODY)

        if body or following.startswith(BODY):
            table[match[1] + match[2]] = re.sub(r"[.\s]+$", "", description)

    return dict(sorted(table.items()))


def build() -> dict[str, dict[str, str]]:
    table = parse_cfop(fetch(SOURCE_URL).decode("utf-8"))
    check_size("cfop", table, MINIMUM)

    return {"cfop": table}
