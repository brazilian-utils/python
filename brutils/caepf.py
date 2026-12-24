import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _is_repeated,
    _only_digits,
    _weighted_sum,
)

CAEPF_LENGTH = 14
CAEPF_FIRST_WEIGHTS = [6, 7, 8, 9, 2, 3, 4, 5, 6, 7, 8, 9]
CAEPF_SECOND_WEIGHTS = [5, 6, 7, 8, 9, 2, 3, 4, 5, 6, 7, 8, 9]
CAEPF_REGEX = re.compile(SEPARATORS.join(["[0-9]{3}"] * 4 + ["[0-9]{2}"]))

# FORMATTING
############


def format_caepf(caepf: str | int, pad: bool = False) -> str:
    """
    Formats a CAEPF number with the official mask.

    Args:
        caepf (str or int): The CAEPF.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_caepf("29311861000184")
        '293.118.610/001-84'
    """
    return _apply_mask(_only_digits(caepf), "000.000.000/000-00", pad)


def parse(caepf: str | int) -> str:
    """
    Removes the formatting characters of a CAEPF and returns only the digits.

    Args:
        caepf (str or int): The CAEPF.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("293.118.610/001-84")
        '29311861000184'
    """
    return _only_digits(caepf)[:CAEPF_LENGTH]


# OPERATIONS
############


def is_valid(caepf: str | int) -> bool:
    """
    Checks whether a CAEPF number is valid.

    Args:
        caepf (str or int): The CAEPF.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("293.118.610/001-84")
        True
        >>> is_valid("293.118.610/001-85")
        False
    """
    if not _is_code(caepf) or not CAEPF_REGEX.fullmatch(str(caepf).strip()):
        return False

    digits = _only_digits(caepf)
    base = digits[:12]

    return not _is_repeated(base) and digits[12:] == _checksum(base)


def _checksum(base: str) -> str:
    """
    Calculate the two check digits of a CAEPF from its first 12 digits.

    Args:
        base (str): The first 12 digits.

    Returns:
        str: The two check digits.
    """
    first = _weighted_sum(base, CAEPF_FIRST_WEIGHTS) % 11 % 10
    second = _weighted_sum(f"{base}{first}", CAEPF_SECOND_WEIGHTS) % 11 % 10

    # The Receita Federal adds 12 to the pair of digits.
    return str((first * 10 + second + 12) % 100).zfill(2)
