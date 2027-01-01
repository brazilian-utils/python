"""
Legal natures (natureza jurídica), the codes in force and the retired ones.

Source: IBGE/CONCLA, Tabela de Natureza Jurídica 2021, detailed structure.
"""

import re
import zlib

from scripts._internals import clean, fetch

SOURCE_URL = "https://concla.ibge.gov.br/images/concla/documentacao/CONCLA-TNJ2021-EstruturaDetalhada.pdf"
SIZE = 92

# Codes of previous tables, which old records still have. From
# https://concla.ibge.gov.br/classificacoes/correspondencias/natureza-juridica.html
RETIRED = {
    "2076": "Sociedade Empresária em Nome Coletivo",
    "2100": (
        "Sociedade Mercantil de Capital e Indústria (extinta pelo NCC/2002)"
    ),
    "2208": "Entidade Binacional Itaipu",
    "3042": "Organização Social",
    "3050": "Organização da Sociedade Civil de Interesse Público (Oscip)",
    "3093": "Unidade Executora (Programa Dinheiro Direto na Escola)",
    "3123": "Partido Político",
    "5002": "Organização Internacional e Outras Instituições Extraterritoriais",
}

# Typos of the PDF
FIXES = {
    "Frente Plebiscitária ou Referendaria": (
        "Frente Plebiscitária ou Referendária"
    ),
}

STREAM_RE = re.compile(rb"stream\r?\n?(.*?)endstream", re.DOTALL)
TEXT_BLOCK_RE = re.compile(r"BT(.*?)ET", re.DOTALL)
POSITION_RE = re.compile(r"([-0-9.]+)\s+([-0-9.]+)\s+Tm")
SHOWN_TEXT_RE = re.compile(
    r"\[((?:[^\[\]\\]|\\.)*)\]\s*TJ|(\((?:[^()\\]|\\.)*\))\s*Tj", re.DOTALL
)
STRING_RE = re.compile(r"\(((?:[^()\\]|\\.)*)\)", re.DOTALL)
ESCAPE_RE = re.compile(r"\\([0-7]{1,3}|.)", re.DOTALL)
LINE_RE = re.compile(r"([0-9]{3})-([0-9])\s*-\s*(.+)")


def _unescape(match: re.Match) -> str:
    """Decode an escape of a PDF string: an octal code or a character."""
    value = match[1]

    if value.isdecimal():
        return chr(int(value, 8))

    return {"n": "\n", "r": "\r", "t": "\t"}.get(value, value)


def read_pdf_lines(pdf: bytes) -> list[str]:
    """Return the lines of text of a PDF, from the top to the bottom."""
    lines = []

    for content in STREAM_RE.findall(pdf):
        try:
            stream = zlib.decompressobj().decompress(content)
        except zlib.error:
            continue  # Not a page

        rows: dict[float, list[tuple[float, str]]] = {}

        for block in TEXT_BLOCK_RE.findall(stream.decode("latin-1")):
            positions = POSITION_RE.findall(block)
            text = "".join(
                ESCAPE_RE.sub(_unescape, string)
                for shown in SHOWN_TEXT_RE.finditer(block)
                for string in STRING_RE.findall(shown[1] or shown[2] or "")
            )

            if positions and text:
                x, y = map(float, positions[-1])
                rows.setdefault(round(y, 1), []).append((x, text))

        for _, row in sorted(rows.items(), reverse=True):
            row.sort(key=lambda piece: piece[0])
            lines.append("".join(text for _, text in row))

    return lines


def parse_legal_natures(lines: list[str]) -> dict[str, str]:
    """Return the description of each code in force, by its 4 digits."""
    table = {}

    for line in lines:
        match = LINE_RE.fullmatch(line.strip())

        if match:
            description = clean(match[3])
            table[match[1] + match[2]] = FIXES.get(description, description)

    return table


def build() -> dict[str, dict[str, str]]:
    table = parse_legal_natures(read_pdf_lines(fetch(SOURCE_URL)))

    if len(table) != SIZE or RETIRED.keys() & table.keys():
        raise ValueError(
            f"{len(table)} legal natures, not the {SIZE} of the 2021 table"
        )

    return {"legal_nature": dict(sorted({**table, **RETIRED}.items()))}
