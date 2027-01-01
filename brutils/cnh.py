import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_repeated,
    _only_digits,
    _random_digits,
    _weighted_sum,
)

CNH_LENGTH = 11


def format_cnh(
    cnh: str | int, pad: bool = False, obfuscate: bool = False
) -> str:
    """
    Formats a Brazilian CNH number.

    Args:
        cnh (str or int): The CNH.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.
        obfuscate (bool, optional): Whether to hide digits with "*". Defaults
            to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cnh("97625655678")
        '976256556-78'
        >>> format_cnh("97625655678", obfuscate=True)
        '***256556-**'
    """
    pattern = "***000000-**" if obfuscate else "000000000-00"

    return _apply_mask(_only_digits(cnh), pattern, pad)


def parse(cnh: str | int) -> str:
    """
    Removes the formatting characters of a CNH and returns only the digits.

    Args:
        cnh (str or int): The CNH.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("976256556-78")
        '97625655678'
    """
    return _only_digits(cnh)[:CNH_LENGTH]


def is_valid_cnh(cnh: str) -> bool:
    """
    Checks whether a CNH is valid. Spaces, dots, hyphens and slashes are
    ignored. It does not check if the document exists.

    Args:
        cnh (str): The CNH.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid_cnh("09770304734")
        True
        >>> is_valid_cnh("097703047-34")
        True
        >>> is_valid_cnh("A09770304734")
        False
    """
    if not isinstance(cnh, str):
        return False

    digits = re.sub(SEPARATORS, "", cnh)

    return (
        re.fullmatch("[0-9]{11}", digits) is not None
        and not _is_repeated(digits)
        and digits[9:] == _calculate_check_digits(digits[:9])
    )


def generate() -> str:
    """
    Generates a valid random CNH.

    Returns:
        str: A valid random value.

    Example:
        >>> generate()
        "97625655678"
    """
    base = _random_digits(9)

    while _is_repeated(base):
        base = _random_digits(9)

    return base + _calculate_check_digits(base)


def _calculate_check_digits(base: str) -> str:
    """
    Calculate the check digits of a CNH.

    Args:
        base (str): The first 9 digits of the CNH.

    Returns:
        str: The 2 check digits. When the first remainder is 10, the first
            digit is 0 and 2 is subtracted from the second remainder.
    """
    first = _weighted_sum(base, range(9, 0, -1)) % 11
    second = _weighted_sum(base, range(1, 10)) % 11

    if first == 10:
        first = 0
        second = (second - 2) % 11

    return f"{first}{second % 10}"
