import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _load_data,
    _only_digits,
    _pad_code,
)
from brutils.schemas.cbo import Cbo

CBO_LENGTH = 6
CBO_REGEX = re.compile(SEPARATORS.join(["[0-9]{4}", "[0-9]{2}"]))

# FORMATTING
############


def format_cbo(cbo: str | int, pad: bool = False) -> str:
    """
    Formats a CBO code with the mask "NNNN-NN".

    Args:
        cbo (str or int): The CBO code.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cbo("212405")
        '2124-05'
    """
    return _apply_mask(_only_digits(cbo), "0000-00", pad)


def parse(cbo: str | int) -> str:
    """
    Removes the formatting characters of a CBO code and returns only the
    digits.

    Args:
        cbo (str or int): The CBO code.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("2124-05")
        '212405'
    """
    return _only_digits(cbo)[:CBO_LENGTH]


# OPERATIONS
############


def is_valid(cbo: str | int) -> bool:
    """
    Checks whether a CBO code exists in the official CBO 2002 table.

    Args:
        cbo (str or int): The CBO code.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("2124-05")
        True
        >>> is_valid("0000-00")
        False
    """
    if not _is_code(cbo):
        return False

    code = _pad_code(cbo, CBO_LENGTH)

    return CBO_REGEX.fullmatch(code) is not None and _only_digits(
        code
    ) in _load_data("cbo")


def get_cbo(cbo: str | int) -> Cbo | None:
    """
    Looks up a CBO code in the official CBO 2002 table.

    Args:
        cbo (str or int): The CBO code.

    Returns:
        Cbo or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_cbo("2124-05")
        {'code': '212405',
         'description': 'Analista de desenvolvimento de sistemas'}
    """
    if not is_valid(cbo):
        return None

    code = _only_digits(_pad_code(cbo, CBO_LENGTH))

    return {"code": code, "description": _load_data("cbo")[code]}
