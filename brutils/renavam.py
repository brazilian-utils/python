import re

from brutils._internals import (
    SEPARATORS,
    _is_code,
    _is_repeated,
    _random_digits,
)

RENAVAM_LENGTH = 11

# The numbers issued before 2013 have 9 digits.
RENAVAM_REGEX = re.compile("[0-9]{9}|[0-9]{11}")

RENAVAM_DV_WEIGHTS = [2, 3, 4, 5, 6, 7, 8, 9, 2, 3]


def _sum_weighted_digits(renavam: str) -> int:
    base_digits = [int(d) for d in renavam[:-1][::-1]]
    return sum(x * y for x, y in zip(base_digits, RENAVAM_DV_WEIGHTS))


def _calculate_renavam_dv(renavam: str):
    weighted_sum = _sum_weighted_digits(renavam)
    dv = 11 - (weighted_sum % 11)
    return 0 if dv >= 10 else dv


def is_valid_renavam(renavam: str | int) -> bool:
    """
    Checks whether a RENAVAM is valid: 11 digits, or 9 in the old ones. Spaces,
    dots, hyphens and slashes are ignored. It does not check if the document
    exists.

    Args:
        renavam (str or int): The RENAVAM.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid_renavam("86769597308")
        True
        >>> is_valid_renavam("0063988496-2")
        True
        >>> is_valid_renavam(639884962)
        True
        >>> is_valid_renavam("12345678901")
        False
    """
    if not _is_code(renavam):
        return False

    digits = re.sub(SEPARATORS, "", str(renavam))

    if not RENAVAM_REGEX.fullmatch(digits):
        return False

    digits = digits.zfill(RENAVAM_LENGTH)

    return not _is_repeated(digits) and _calculate_renavam_dv(digits) == int(
        digits[-1]
    )


def generate() -> str:
    """
    Generates a valid random RENAVAM number.

    Returns:
        str: A valid random value.

    Example:
        >>> generate()
        "72028649661"
    """
    base = _random_digits(10)

    while _is_repeated(base):
        base = _random_digits(10)

    return f"{base}{_calculate_renavam_dv(base + '0')}"
