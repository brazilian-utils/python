import re
from functools import lru_cache

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _load_data,
    _only_digits,
    _pad_code,
)

NCM_LENGTH = 8
NCM_REGEX = re.compile(SEPARATORS.join(["[0-9]{4}", "[0-9]{2}", "[0-9]{2}"]))

# FORMATTING
############


def format_ncm(ncm: str | int, pad: bool = False) -> str:
    """
    Formats an NCM code.

    Args:
        ncm (str or int): The NCM code.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_ncm("84713012")
        '8471.30.12'
    """
    return _apply_mask(_only_digits(ncm), "0000.00.00", pad)


def parse(ncm: str | int) -> str:
    """
    Removes the formatting characters of an NCM code and returns only the
    digits.

    Args:
        ncm (str or int): The NCM code.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("8471.30.12")
        '84713012'
    """
    return _only_digits(ncm)[:NCM_LENGTH]


# OPERATIONS
############


def is_valid(ncm: str | int) -> bool:
    """
    Checks whether an NCM code exists in the official table.

    Args:
        ncm (str or int): The NCM code.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("8471.30.12")
        True
        >>> is_valid("9999.99.99")
        False
    """
    if not _is_code(ncm):
        return False

    code = _pad_code(ncm, NCM_LENGTH)

    return (
        NCM_REGEX.fullmatch(code) is not None
        and _only_digits(code) in _load_codes()
    )


@lru_cache(maxsize=1)
def _load_codes() -> frozenset[str]:
    """
    Load the codes of the table as a set, because it has over 10 thousand.

    Returns:
        frozenset[str]: The codes, with 8 digits.
    """
    return frozenset(_load_data("ncm"))
