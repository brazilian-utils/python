"""
Subitems of the service list of the Lei Complementar 116/2003.

Source: Sistema Nacional NFS-e, sheet LISTA.SERV.NAC. of the ANEXO B.
"""

import re
from html import unescape
from urllib.parse import urljoin

from scripts._internals import check_size, clean, fetch, read_xlsx

SOURCE_URL = "https://www.gov.br/nfse/pt-br/biblioteca/documentacao-tecnica/documentacao-atual"
SHEET = "LISTA.SERV.NAC."
HEADER = [
    "CÓDIGO DE TRIBUTAÇÃO NACIONAL",
    "ITEM",
    "SUBITEM",
    "DESDOBRO NACIONAL",
    "DESCRIÇÃO",
]
MINIMUM = 190

# The name of the file has its version and date. The link can be in the HTML or
# in the JSON the page is built from, where the slashes are escaped.
LINK_RE = re.compile(
    r'href=\\?"([^"\\]*anexo[-_]b[-_]nbs2[-_]lista[-_]servico[-_]nacional'
    r'[^"\\]*\.xlsx)\\?"',
    re.IGNORECASE,
)

# The list of the law ends at the item 40: 99 only exists in the sheet
LAST_ITEM = 40


def find_workbook(html: str) -> str:
    """Return the URL of the ANEXO B, from the documentation page."""
    match = LINK_RE.search(html.replace(r"\u002F", "/"))

    if match is None:
        raise ValueError("the documentation page has no link to the ANEXO B")

    return urljoin(SOURCE_URL, unescape(match[1]))


def parse_service_items(rows: list[list[str]]) -> dict[str, str]:
    """Return the description of each subitem, by its 4 digits."""
    header, *body = rows

    if [clean(cell) for cell in header[:5]] != HEADER:
        raise ValueError(f"unexpected header: {header}")

    table = {}

    for _, item, subitem, split, description in (
        row[:5] for row in body if len(row) >= 5
    ):
        # The other rows are an item, or a code that a subitem is split into
        if (
            item.isdecimal()
            and int(item) <= LAST_ITEM
            and subitem.isdecimal()
            and int(subitem) > 0
            and split == "0"
            and clean(description)
        ):
            table[item.zfill(2) + subitem.zfill(2)] = clean(description)

    return dict(sorted(table.items()))


def build() -> dict[str, dict[str, str]]:
    url = find_workbook(fetch(SOURCE_URL).decode("utf-8"))
    # The link itself opens a page about the file
    workbook = fetch(f"{url}/@@download/file")
    table = parse_service_items(read_xlsx(workbook)[SHEET])
    check_size("service_item", table, MINIMUM)

    return {"service_item": table}
