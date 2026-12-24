import re

from brutils._internals import _apply_mask, _load_data, _only_alphanumeric
from brutils.schemas.cid10 import Cid10

CID10_LENGTH = 4
CID10_REGEX = re.compile(r"[A-Za-z][0-9]{2}(?:\.?[0-9])?")

# FORMATTING
############


def format_cid10(cid10: str) -> str:
    """
    Formats a CID-10 code.

    Args:
        cid10 (str): The CID-10 code.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cid10("A000")
        'A00.0'
    """
    return _apply_mask(parse(cid10), "000.0")


def parse(cid10: str) -> str:
    """
    Removes the formatting of a CID-10 code.

    Args:
        cid10 (str): The CID-10 code.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("A00.0")
        'A000'
    """
    if not isinstance(cid10, str):
        return ""

    return _only_alphanumeric(cid10)[:CID10_LENGTH]


# OPERATIONS
############


def is_valid(cid10: str) -> bool:
    """
    Checks whether a CID-10 code exists in the official DATASUS tables.

    Args:
        cid10 (str): The CID-10 code.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("A00.0")
        True
        >>> is_valid("A00.5")
        False
    """
    return (
        isinstance(cid10, str)
        and CID10_REGEX.fullmatch(cid10.strip()) is not None
        and _only_alphanumeric(cid10) in _load_data("cid10")
    )


def get_cid10(cid10: str) -> Cid10 | None:
    """
    Looks up a CID-10 code and returns its official description.

    Args:
        cid10 (str): The CID-10 code.

    Returns:
        Cid10 or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_cid10("A00.0")
        {'code': 'A000',
         'description': 'Cólera devida a Vibrio cholerae 01, biótipo '
                        'cholerae'}
    """
    if not is_valid(cid10):
        return None

    code = _only_alphanumeric(cid10)

    return {"code": code, "description": _load_data("cid10")[code]}
