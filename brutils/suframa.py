import re
from random import randint

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _mod11_remainder,
    _only_digits,
    _random_digits,
)

SUFRAMA_LENGTH = 9
SUFRAMA_REGEX = re.compile(
    SEPARATORS.join(["[0-9]{1,2}", "[0-9]{4}", "[0-9]{2}", "[0-9]"])
)

# FORMATTING
############


def format_suframa(suframa: str | int, pad: bool = False) -> str:
    """
    Formats an Inscrição SUFRAMA as "SS.NNNN.LLD".

    Args:
        suframa (str or int): The Inscrição SUFRAMA.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_suframa("123456789")
        '12.3456.789'
    """
    return _apply_mask(_only_digits(suframa), "00.0000.000", pad)


def parse(suframa: str | int) -> str:
    """
    Removes the formatting characters of an Inscrição SUFRAMA and returns only
    the digits.

    Args:
        suframa (str or int): The Inscrição SUFRAMA.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("12.3456.789")
        '123456789'
    """
    return _only_digits(suframa)[:SUFRAMA_LENGTH]


# OPERATIONS
############


def is_valid(suframa: str) -> bool:
    """
    Checks whether an Inscrição SUFRAMA is valid.

    Args:
        suframa (str): The Inscrição SUFRAMA.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("12.3456.789")
        True
        >>> is_valid("12.3456.780")
        False
    """
    if not isinstance(suframa, str) or not SUFRAMA_REGEX.fullmatch(
        suframa.strip()
    ):
        return False

    digits = _only_digits(suframa).zfill(SUFRAMA_LENGTH)

    return not digits.startswith("00") and digits[-1] == _checksum(digits[:-1])


def generate() -> str:
    """
    Generates a random Inscrição SUFRAMA with a valid check digit.

    Returns:
        str: A valid random value.

    Example:
        >>> generate()
        "123456789"
    """
    base = str(randint(1, 99)).zfill(2) + _random_digits(6)

    return base + _checksum(base)


def _checksum(base: str) -> str:
    """
    Calculate the check digit of an Inscrição SUFRAMA.

    Args:
        base (str): The first 8 digits.

    Returns:
        str: The check digit.
    """
    remainder = _mod11_remainder(base)

    return "0" if remainder < 2 else str(11 - remainder)
