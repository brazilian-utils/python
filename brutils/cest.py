import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _load_data,
    _only_digits,
    _pad_code,
)
from brutils.schemas.cest import Cest

CEST_LENGTH = 7
CEST_REGEX = re.compile(SEPARATORS.join(["[0-9]{2}", "[0-9]{3}", "[0-9]{2}"]))

# FORMATTING
############


def format_cest(cest: str | int, pad: bool = False) -> str:
    """
    Formats a CEST as "NN.NNN.NN".

    Args:
        cest (str or int): The CEST.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cest("0100100")
        '01.001.00'
    """
    return _apply_mask(_only_digits(cest), "00.000.00", pad)


def parse(cest: str | int) -> str:
    """
    Removes the formatting characters of a CEST and returns only the digits.

    Args:
        cest (str or int): The CEST.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("01.001.00")
        '0100100'
    """
    return _only_digits(cest)[:CEST_LENGTH]


# OPERATIONS
############


def is_valid(cest: str | int) -> bool:
    """
    Checks whether a CEST is in force.

    Args:
        cest (str or int): The CEST.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("01.001.00")
        True
        >>> is_valid("99.999.99")
        False
    """
    if not _is_code(cest):
        return False

    code = _pad_code(cest, CEST_LENGTH)

    return CEST_REGEX.fullmatch(code) is not None and _only_digits(
        code
    ) in _load_data("cest")


def get_cest(cest: str | int) -> Cest | None:
    """
    Looks up a CEST in Convênio ICMS 142/18.

    Args:
        cest (str or int): The CEST.

    Returns:
        Cest or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_cest("05.001.00")
        {'code': '0500100', 'description': 'Cimento', 'segment': 'Cimentos'}
    """
    if not is_valid(cest):
        return None

    code = _only_digits(_pad_code(cest, CEST_LENGTH))

    return {
        "code": code,
        "description": _load_data("cest")[code],
        "segment": _load_data("cest_segments")[code[:2]],
    }
