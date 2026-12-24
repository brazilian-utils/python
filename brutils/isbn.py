import re

from brutils import gtin
from brutils._internals import SEPARATORS, _load_data, _only_digits
from brutils.schemas.isbn import IsbnInfo

ISBN_LENGTH = 13
ISBN_REGEX = re.compile(
    SEPARATORS.join(["9", "7", "[89]"]) + f"(?:{SEPARATORS}[0-9]){{10}}"
)
# 979-0 is the prefix of printed music (ISMN).
ISMN_PREFIX = "9790"
BRAZIL_AGENCY = "Brazil"

# FORMATTING
############


def format_isbn(isbn: str) -> str:
    """
    Formats an ISBN-13 with hyphens between its elements.

    Args:
        isbn (str): The ISBN-13.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_isbn("9788533302273")
        '978-85-333-0227-3'
    """
    info = get_isbn_info(isbn)

    if info is None:
        return ""

    return "-".join(
        [
            info["prefix"],
            info["registration_group"],
            info["registrant"],
            info["publication"],
            str(info["check_digit"]),
        ]
    )


def parse(isbn: str) -> str:
    """
    Removes the label and the formatting characters of an ISBN and returns only
    the digits.

    Args:
        isbn (str): The ISBN-13.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("ISBN 978-85-333-0227-3")
        '9788533302273'
    """
    return _only_digits(isbn)[:ISBN_LENGTH] if isinstance(isbn, str) else ""


# OPERATIONS
############


def is_valid(isbn: str) -> bool:
    """
    Checks whether an ISBN-13 is valid.

    Args:
        isbn (str): The ISBN-13.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("978-85-333-0227-3")
        True
        >>> is_valid("978-85-333-0227-4")
        False
    """
    if not isinstance(isbn, str) or not ISBN_REGEX.fullmatch(isbn.strip()):
        return False

    digits = _only_digits(isbn)

    return not digits.startswith(ISMN_PREFIX) and gtin.is_valid(digits)


def get_isbn_info(isbn: str) -> IsbnInfo | None:
    """
    Splits an ISBN-13 into its elements.

    Args:
        isbn (str): The ISBN-13.

    Returns:
        IsbnInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_isbn_info("9788533302273")
        {'isbn': '9788533302273',
         'prefix': '978',
         'registration_group': '85',
         'registrant': '333',
         'publication': '0227',
         'check_digit': 3,
         'agency': 'Brazil',
         'is_brazilian': True}
    """
    if not is_valid(isbn):
        return None

    digits = _only_digits(isbn)
    ranges = _load_data("isbn_ranges")
    prefix, body = digits[:3], digits[3:-1]

    group_length = _get_element_length(ranges["prefixes"][prefix], body)
    group, body = body[:group_length], body[group_length:]

    if f"{prefix}-{group}" not in ranges["groups"]:
        return None

    agency, rules = ranges["groups"][f"{prefix}-{group}"]
    registrant_length = _get_element_length(rules, body)

    if registrant_length == 0:
        return None

    return {
        "isbn": digits,
        "prefix": prefix,
        "registration_group": group,
        "registrant": body[:registrant_length],
        "publication": body[registrant_length:],
        "check_digit": int(digits[-1]),
        "agency": agency,
        "is_brazilian": agency == BRAZIL_AGENCY,
    }


def _get_element_length(rules: str, digits: str) -> int:
    """
    Read the length of the next element of an ISBN from its range rules.

    Args:
        rules (str): The rules separated by commas. In each one, the last
            digit is the length of the element and the others are the last
            number of the range, without the nines at the end: "193" goes
            up to 1999999 and gives 3 digits.
        digits (str): The digits of the ISBN from the element on.

    Returns:
        int: The length, or 0 if the range is not in use.
    """
    value = digits[:7].ljust(7, "0")

    return next(
        int(rule[-1])
        for rule in rules.split(",")
        if value <= rule[:-1].ljust(7, "9")
    )
