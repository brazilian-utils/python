"""
ISBN ranges, which tell the size of each element of an ISBN.

Source: International ISBN Agency, RangeMessage.
"""

import re
from xml.etree import ElementTree

from scripts._internals import check_size, fetch

SOURCE_URL = "https://www.isbn-international.org/export_rangemessage.xml"
LAST_VALUE = 9_999_999
MINIMUM_GROUPS = 200


def parse_rules(entry: ElementTree.Element) -> str:
    """
    Write the ranges of an entry, which cover the 7 digits after its prefix.
    Each one starts where the previous one ended and is written as its last
    value, without the 9s at the end, followed by the size of the element: "12"
    is a size of 2 up to 1999999. The size 0 is a range that is not in use.
    """
    rules = []
    following = 0

    def add(end: int, size: str) -> None:
        rules.append(f"{end:07}".rstrip("9") + size)

    for rule in entry.iter("Rule"):
        value = rule.findtext("Range", "").strip()
        size = rule.findtext("Length", "").strip()

        if not re.fullmatch(r"[0-9]{7}-[0-9]{7}", value) or not re.fullmatch(
            r"[0-9]", size
        ):
            raise ValueError(f"unexpected range: {value} {size}")

        start, end = map(int, value.split("-"))

        if not following <= start <= end:
            raise ValueError(f"range out of order: {value}")

        if start > following:
            add(start - 1, "0")

        add(end, size)
        following = end + 1

    if following <= LAST_VALUE:
        add(LAST_VALUE, "0")

    return ",".join(rules)


def parse_isbn_ranges(content: bytes) -> dict[str, dict]:
    """Return the ranges of the prefixes and of the groups."""
    message = ElementTree.fromstring(content)

    return {
        "prefixes": {
            entry.findtext("Prefix", "").strip(): parse_rules(entry)
            for entry in message.iter("EAN.UCC")
        },
        "groups": {
            entry.findtext("Prefix", "").strip(): [
                entry.findtext("Agency", "").strip(),
                parse_rules(entry),
            ]
            for entry in message.iter("Group")
        },
    }


def build() -> dict[str, dict]:
    ranges = parse_isbn_ranges(fetch(SOURCE_URL))
    check_size("isbn_ranges", ranges["prefixes"], 2)
    check_size("isbn_ranges", ranges["groups"], MINIMUM_GROUPS)

    return {"isbn_ranges": ranges}
