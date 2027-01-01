"""Private helpers of the scripts that build the data files."""

import json
import posixpath
import re
import ssl
import time
from collections.abc import Sized
from datetime import date
from html.parser import HTMLParser
from io import BytesIO
from pathlib import Path
from typing import Any, Final
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from xml.etree import ElementTree
from zipfile import ZipFile

DATA_DIR: Final[Path] = (
    Path(__file__).resolve().parent.parent / "brutils" / "data"
)

TIMEOUT: Final[int] = 60
RETRIES: Final[int] = 2
RETRYABLE_STATUSES: Final[set[int]] = {429, 500, 502, 503, 504}

SHEET_NAMESPACE: Final[str] = (
    "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
)
RELATIONSHIP_ID: Final[str] = (
    "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
)


def fetch(
    url: str,
    headers: dict[str, str] | None = None,
    extra_ca: Path | None = None,
) -> bytes:
    """
    Download a file, trying again when the server is busy. `extra_ca` is a
    certificate to trust besides the ones of the system, in this request only.
    """
    context = ssl.create_default_context()

    if extra_ca:
        context.load_verify_locations(extra_ca)

    request = Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; build-data)",
            **(headers or {}),
        },
    )

    for attempt in range(RETRIES + 1):
        try:
            with urlopen(request, timeout=TIMEOUT, context=context) as response:
                return response.read()
        except (URLError, TimeoutError, ConnectionError) as error:
            is_final = (
                isinstance(error, HTTPError)
                and error.code not in RETRYABLE_STATUSES
            )

            if is_final or attempt == RETRIES:
                raise

            time.sleep(attempt + 1)

    raise AssertionError("unreachable")  # pragma: no cover


def clean(text: str) -> str:
    """Strip a text and collapse its whitespace."""
    return re.sub(r"\s+", " ", text).strip()


class _TextParser(HTMLParser):
    """Collect the text of an HTML fragment."""

    def __init__(self) -> None:
        super().__init__()
        self.pieces: list[str] = []

    def handle_data(self, data: str) -> None:
        self.pieces.append(data)


def strip_tags(html: str) -> str:
    """Return the text of an HTML fragment."""
    parser = _TextParser()
    parser.feed(html)
    parser.close()

    return clean("".join(parser.pieces))


def parse_date(text: str) -> date:
    """Parse a dd/mm/yyyy date."""
    match = re.fullmatch(r"([0-9]{2})/([0-9]{2})/([0-9]{4})", text)

    if match is None:
        raise ValueError(f"not a dd/mm/yyyy date: {text!r}")

    day, month, year = map(int, match.groups())

    return date(year, month, day)


def check_size(name: str, table: Sized, minimum: int) -> None:
    """
    Fail when a table has fewer entries than a complete one, which means that
    the layout of the source changed and it was not read right.
    """
    if len(table) < minimum:
        raise ValueError(
            f"{name}: {len(table)} entries, but a complete table has at least "
            f"{minimum}. The layout of the source probably changed."
        )


def read_xlsx(content: bytes) -> dict[str, list[list[str]]]:
    """
    Read the sheets of an .xlsx workbook, by name. Every cell is a text, and
    an absent one is "".
    """
    with ZipFile(BytesIO(content)) as workbook:
        relationships = {
            item.get("Id"): item.get("Target", "")
            for item in _read_xml(workbook, "xl/_rels/workbook.xml.rels")
        }
        strings = []

        if "xl/sharedStrings.xml" in workbook.namelist():
            strings = [
                _join_runs(item)
                for item in _read_xml(workbook, "xl/sharedStrings.xml")
            ]

        return {
            sheet.get("name", ""): _read_sheet(
                _read_xml(
                    workbook,
                    posixpath.normpath(
                        posixpath.join(
                            "/xl", relationships[sheet.get(RELATIONSHIP_ID)]
                        )
                    ).lstrip("/"),
                ),
                strings,
            )
            for sheet in _read_xml(workbook, "xl/workbook.xml").iter(
                f"{SHEET_NAMESPACE}sheet"
            )
        }


def _read_xml(workbook: ZipFile, path: str) -> ElementTree.Element:
    """Parse one of the files of a workbook."""
    return ElementTree.fromstring(workbook.read(path))


def _join_runs(item: ElementTree.Element) -> str:
    """Join the pieces of a text, which has one for each style."""
    return "".join(
        text.text or ""
        for path in ("t", "r/t")
        for text in item.findall(
            "/".join(SHEET_NAMESPACE + tag for tag in path.split("/"))
        )
    )


def _read_sheet(
    sheet: ElementTree.Element, strings: list[str]
) -> list[list[str]]:
    """Read the rows of a sheet, without the empty ones."""
    rows = []

    for row in sheet.iter(f"{SHEET_NAMESPACE}row"):
        cells: dict[int, str] = {}

        for cell in row.iter(f"{SHEET_NAMESPACE}c"):
            column = 0

            for letter in re.sub(r"[^A-Z]", "", cell.get("r", "")):
                column = column * 26 + ord(letter) - ord("A") + 1

            value = cell.findtext(f"{SHEET_NAMESPACE}v") or ""
            inline = cell.find(f"{SHEET_NAMESPACE}is")

            if inline is not None:
                value = _join_runs(inline)
            elif cell.get("t") == "s":
                value = strings[int(value)]

            cells[column] = value

        if cells:
            rows.append(
                [cells.get(column, "") for column in range(1, max(cells) + 1)]
            )

    return rows


def dump(data: Any, indent: str = "") -> str:
    """
    Write a table as JSON with one entry on each line, so that the diff of an
    update shows the entries that changed.
    """
    inner = indent + "  "

    if isinstance(data, dict):
        lines = [
            f"{_dump_line(key)}: "
            + (
                dump(value, inner)
                if isinstance(value, dict)
                else _dump_line(value)
            )
            for key, value in data.items()
        ]
        start, end = "{}"
    else:
        lines = [_dump_line(item) for item in data]
        start, end = "[]"

    content = ",\n".join(inner + line for line in lines)

    return f"{start}\n{content}\n{indent}{end}"


def _dump_line(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False)


def write_data(name: str, data: Any) -> None:
    """Write one of the files of brutils/data."""
    if not data:
        raise ValueError(f"{name}: refusing to write an empty file")

    (DATA_DIR / f"{name}.json").write_text(
        dump(data) + "\n", encoding="utf-8", newline="\n"
    )
