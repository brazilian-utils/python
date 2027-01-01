"""
CEST (Código Especificador da Substituição Tributária) and its segments.

Source: CONFAZ, annexes of the Convênio ICMS 142/18.
"""

import re
from datetime import date

from scripts._internals import check_size, fetch, strip_tags

SOURCE_URL = (
    "https://www.confaz.fazenda.gov.br/legislacao/convenios/2018/CV142_18"
)
MINIMUM = 1000

# Annex I has the segments, and each one of the others the goods of a segment.
# The page has more annexes after them, which repeat goods or have forms.
ANNEXES = (
    "I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX "
    "XXI XXII XXIII XXIV XXV XXVI"
).split()

ANNEX_RE = re.compile(r'<p class="A6-1Subtitulo"[^>]*>\s*ANEXO ([IVX]+)\s*</p>')
ROW_RE = re.compile(r"<tr[^>]*>(.*?)</tr>", re.DOTALL)
CELL_RE = re.compile(r"<td[^>]*>(.*?)</td>", re.DOTALL)
CEST_RE = re.compile(r"[0-9]{2}\.[0-9]{3}\.[0-9]{2}")
SEGMENT_RE = re.compile(r"[0-9]{2}")

# The page keeps the previous wordings of a row, in green or below a note
SUPERSEDED_ROW_RE = re.compile(r'class="[^"]*verde[^"]*"')
NOTE_RE = re.compile(r'class="[^"]*Remiss[^"]*"')
SUPERSEDED_NOTE_RE = re.compile(r"Redação (?:anterior|original)")

# "efeitos a partir de 01.02.25", "efeitos 01.06.21", "efeitos ... 1º.01.27"
EFFECTIVE_FROM_RE = re.compile(
    r"efeitos(?: a partir)?(?: de)? "
    r"(1[º°o]|[0-9]{2})\.([0-9]{2})\.([0-9]{2})\b"
)


def split_annexes(html: str) -> dict[str, str]:
    """Return the HTML of each annex, by its number."""
    headings = list(ANNEX_RE.finditer(html))
    ends = [heading.start() for heading in headings[1:]] + [len(html)]

    return {
        heading[1]: html[heading.start() : end]
        for heading, end in zip(headings, ends)
    }


def read_current_rows(
    html: str, column: int, code_re: re.Pattern
) -> list[list[str]]:
    """
    Return the cells of the rows in force of an annex. The rows of the table
    are the ones with a code in a column.
    """
    rows = []
    is_superseded = False

    for row in ROW_RE.findall(html):
        cells = [strip_tags(cell) for cell in CELL_RE.findall(row)]

        # A note tells whether the next row is a previous wording
        if len(cells) <= column or not code_re.fullmatch(cells[column]):
            is_superseded = bool(
                NOTE_RE.search(row)
                and cells
                and SUPERSEDED_NOTE_RE.match(cells[0])
            )
            continue

        if not is_superseded and not SUPERSEDED_ROW_RE.search(row):
            rows.append(cells)

        is_superseded = False

    return rows


def check_amendments(html: str, today: date) -> None:
    """Fail when the page already has a wording that is not in force yet."""
    for day, month, year in EFFECTIVE_FROM_RE.findall(strip_tags(html)):
        day = "01" if day.startswith("1") and not day.isdecimal() else day

        if date(2000 + int(year), int(month), int(day)) > today:
            raise ValueError(
                f"an amendment is only in force from {day}.{month}.{year} on: "
                "review which wording applies"
            )


def parse_segments(html: str) -> dict[str, str]:
    """Return the name of each segment, by its 2 digits."""
    segments: dict[str, str] = {}

    for _, name, code in read_current_rows(html, 2, SEGMENT_RE):
        if not name or code in segments:
            raise ValueError(f"segment {code} is empty or repeated")

        segments[code] = name

    return dict(sorted(segments.items()))


def parse_goods(html: str) -> dict[str, str]:
    """Return the description of each CEST of an annex, by its 7 digits."""
    goods: dict[str, str] = {}

    # Some rows of the page have an empty cell after the description
    for _, cest, _, description, *extra in read_current_rows(html, 1, CEST_RE):
        if any(extra):
            raise ValueError(f"CEST {cest} has more cells than expected")

        if description.upper().startswith("REVOGADO"):
            continue

        code = cest.replace(".", "")
        description = re.sub(r"[.;\s]+$", "", description)

        if not description or code in goods:
            raise ValueError(f"CEST {code} is empty or repeated")

        goods[code] = description

    if len({code[:2] for code in goods}) != 1:
        raise ValueError("an annex does not have the goods of one segment")

    return goods


def parse_cest(html: str, today: date) -> dict[str, dict[str, str]]:
    """Return the CEST table and the segments."""
    annexes = split_annexes(html)

    if list(annexes)[: len(ANNEXES)] != ANNEXES:
        raise ValueError(f"unexpected annexes: {', '.join(annexes)}")

    annexes = {number: annexes[number] for number in ANNEXES}

    for annex in annexes.values():
        check_amendments(annex, today)

    segments = parse_segments(annexes.pop("I"))
    table: dict[str, str] = {}

    for number, annex in annexes.items():
        goods = parse_goods(annex)

        if goods.keys() & table.keys():
            raise ValueError(f"annex {number} repeats codes of another one")

        table.update(goods)

    missing = {code[:2] for code in table} - segments.keys()

    if missing:
        raise ValueError(f"unknown segments: {sorted(missing)}")

    return {"cest": dict(sorted(table.items())), "cest_segments": segments}


def build() -> dict[str, dict[str, str]]:
    files = parse_cest(fetch(SOURCE_URL).decode("utf-8"), date.today())
    check_size("cest", files["cest"], MINIMUM)

    return files
