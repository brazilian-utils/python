"""
CST-IBS/CBS and cClassTrib, the codes in force today.

Source: Portal Nacional da NF-e, "Documentos" > "Diversos", the newest "Tabela
de Classificação Tributária do IBS e CBS" (Informe Técnico 2025.002).
"""

import re
from datetime import date, timedelta
from html import unescape
from pathlib import Path
from urllib.parse import urljoin

from scripts._internals import (
    check_size,
    clean,
    fetch,
    parse_date,
    read_xlsx,
    strip_tags,
)

PORTAL_URL = "https://www.nfe.fazenda.gov.br/portal/"
SOURCE_URL = f"{PORTAL_URL}listaConteudo.aspx?tipoConteudo=/NJarYc9nus="

# Without this cookie the portal redirects to its home page
HEADERS = {"Cookie": "AspxAutoDetectCookieSupport=1"}

# The portal uses the "ISRG Root YR" of Let's Encrypt, which many systems do not
# have yet, and does not send this copy of it, signed by the "ISRG Root X1".
PORTAL_CA = Path(__file__).parent / "data" / "isrg-root-yr-by-x1.pem"

LINK_RE = re.compile(
    r'<a[^>]*href="(exibirArquivo\.aspx\?conteudo=[^"]*)"[^>]*>(.*?)</a>',
    re.DOTALL,
)
TITLE_RE = re.compile(
    r"Tabela de (?:Código de )?Classificação Tributária do IBS"
    r".*Publicada em ([0-9]{2}/[0-9]{2}/[0-9]{4})"
)

MINIMUM_CST = 15
MINIMUM_CLASS_TRIB = 150


def find_workbook(html: str) -> str:
    """Return the URL of the newest table, from the listing page."""
    tables = []

    for link, title in LINK_RE.findall(html):
        match = TITLE_RE.search(strip_tags(title.replace("<", " <")))

        if match:
            tables.append((parse_date(match[1]), link))

    if not tables:
        raise ValueError("the listing page has no table")

    # The first one of the listing wins when two have the same date
    _, link = max(tables, key=lambda table: table[0])

    return urljoin(PORTAL_URL, unescape(link).replace(" ", "+"))


def is_in_force(row: dict[str, str], today: date) -> bool:
    """
    Tell whether a classification is in force. The dates are numbers of days,
    as Excel writes them, and a row that is still in force has no end.
    """

    def read_date(column: str, default: date) -> date:
        if column not in row:
            return default

        return date(1899, 12, 30) + timedelta(days=float(row[column]))

    start = read_date("dIniVig", date.min)
    end = read_date("dFimVig", date.max)

    return start <= today <= end


def parse_ibs_cbs(
    sheets: dict[str, list[list[str]]], today: date
) -> dict[str, dict]:
    """Return the CST table and the classifications of the workbook."""
    rows = []

    for header, *body in filter(None, sheets.values()):
        for row in body:
            cells = zip(map(clean, header), map(clean, row))
            rows.append({key: value for key, value in cells if key and value})

    # One of the sheets has the CSTs, and the other one the classifications
    cst = {
        row["CST-IBS/CBS"]: row["Descrição CST-IBS/CBS"]
        for row in rows
        if "cClassTrib" not in row
        and "CST-IBS/CBS" in row
        and "Descrição CST-IBS/CBS" in row
    }
    class_trib = {
        row["cClassTrib"]: [row["Nome cClassTrib"], row["Descrição cClassTrib"]]
        for row in rows
        if "cClassTrib" in row and is_in_force(row, today)
    }

    for code in cst:
        if not re.fullmatch(r"[0-9]{3}", code):
            raise ValueError(f"unexpected CST: {code}")

    for code in class_trib:
        if not re.fullmatch(r"[0-9]{6}", code) or code[:3] not in cst:
            raise ValueError(f"unexpected cClassTrib: {code}")

    return {
        "cst_ibs_cbs": dict(sorted(cst.items())),
        "class_trib": dict(sorted(class_trib.items())),
    }


def build() -> dict[str, dict]:
    url = find_workbook(fetch(SOURCE_URL, HEADERS, PORTAL_CA).decode("utf-8"))
    files = parse_ibs_cbs(
        read_xlsx(fetch(url, HEADERS, PORTAL_CA)), date.today()
    )
    check_size("cst_ibs_cbs", files["cst_ibs_cbs"], MINIMUM_CST)
    check_size("class_trib", files["class_trib"], MINIMUM_CLASS_TRIB)

    return files
