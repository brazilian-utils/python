import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _is_repeated,
    _only_digits,
    _weighted_sum,
)

CEI_LENGTH = 12
CEI_WEIGHTS = [7, 4, 1, 8, 5, 2, 1, 6, 3, 7, 4]
CEI_REGEX = re.compile(
    SEPARATORS.join(["[0-9]{2}", "[0-9]{3}", "[0-9]{5}", "[0-9]{2}"])
)

# FORMATTING
############


def format_cei(cei: str | int, pad: bool = False) -> str:
    """
    Formats a CEI number with the usual "00.000.00000/00" mask.

    Args:
        cei (str or int): The CEI.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cei("115830024985")
        '11.583.00249/85'
    """
    return _apply_mask(_only_digits(cei), "00.000.00000/00", pad)


def parse(cei: str | int) -> str:
    """
    Removes the formatting characters of a CEI and returns only the digits.

    Args:
        cei (str or int): The CEI.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("11.583.00249/85")
        '115830024985'
    """
    return _only_digits(cei)[:CEI_LENGTH]


# OPERATIONS
############


def is_valid(cei: str | int) -> bool:
    """
    Checks whether a CEI number is valid.

    Args:
        cei (str or int): The CEI.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("11.583.00249/85")
        True
        >>> is_valid("11.583.00249/86")
        False
    """
    if not _is_code(cei) or not CEI_REGEX.fullmatch(str(cei).strip()):
        return False

    digits = _only_digits(cei)

    return not _is_repeated(digits) and _checksum(digits[:-1]) == int(
        digits[-1]
    )


def _checksum(base: str) -> int:
    """
    Calculate the check digit of a CEI or CNO from its first 11 digits.

    Args:
        base (str): The first 11 digits.

    Returns:
        int: The check digit.
    """
    total = _weighted_sum(base, CEI_WEIGHTS)

    return -(total // 10 + total % 10) % 10
