import re

from brutils._internals import (
    _apply_mask,
    _is_repeated,
    _only_digits,
    _random_digits,
)

PIS_LENGTH = 11
PIS_CHARACTERS_REGEX = re.compile(r"[0-9\s().,*/-]*")

WEIGHTS = [3, 2, 9, 8, 7, 6, 5, 4, 3, 2]

# FORMATTING
############


def remove_symbols(pis: str) -> str:
    """
    Remove formatting symbols from a PIS.

    This function takes a PIS (Programa de Integração Social) string with
    formatting symbols and returns a cleaned version with no symbols.

    Args:
        pis (str): A PIS string that may contain formatting symbols.

    Returns:
        str: A cleaned PIS string with no formatting symbols.

    Example:
        >>> remove_symbols("123.456.789-09")
        '12345678909'
        >>> remove_symbols("98765432100")
        '98765432100'
    """
    return pis.replace(".", "").replace("-", "")


def format_pis(
    pis: str | int, pad: bool = False, obfuscate: bool = False
) -> str:
    """
    Formats a PIS. An incomplete value is formatted as far as it goes, and the
    check digits are not verified.

    Args:
        pis (str or int): The value to format.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.
        obfuscate (bool, optional): Whether to hide digits with "*". Defaults
            to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_pis("12345678909")
        '123.45678.90-9'
        >>> format_pis("1234567")
        '123.4567'
    """
    pattern = "***.00000.00-*" if obfuscate else "000.00000.00-0"

    return _apply_mask(_only_digits(pis), pattern, pad)


def parse(pis: str | int) -> str:
    """
    Removes the formatting characters of a PIS number and returns only the
    digits.

    Args:
        pis (str or int): The PIS.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("123.45678.90-9")
        '12345678909'
    """
    return _only_digits(pis)[:PIS_LENGTH]


# OPERATIONS
############


def is_valid(pis: str) -> bool:
    """
    Checks whether a PIS is valid. Symbols are accepted. It does not check if
    the document exists.

    Args:
        pis (str): The value to check.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("12038619494")
        True
        >>> is_valid("120.38619.49-4")
        True
        >>> is_valid("12038619490")
        False
    """
    if not isinstance(pis, str) or not PIS_CHARACTERS_REGEX.fullmatch(pis):
        return False

    digits = _only_digits(pis)

    return (
        len(digits) == PIS_LENGTH
        and not _is_repeated(digits)
        and digits[-1] == str(_checksum(digits[:-1]))
    )


def generate() -> str:
    """
    Generates a random valid PIS.

    Returns:
        str: A valid PIS, without symbols.

    Example:
        >>> generate()
        "12038619494"
    """
    base = _random_digits(PIS_LENGTH - 1)

    while _is_repeated(base):
        base = _random_digits(PIS_LENGTH - 1)

    return base + str(_checksum(base))


def _checksum(base_pis: str) -> int:
    """
    Calculate the checksum digit of the given `base_pis` string.

    Args:
        base_pis (str): The first 10 digits of a PIS number as a string.

    Returns:
        int: The checksum digit.
    """
    pis_digits = list(map(int, base_pis))
    pis_sum = sum(digit * weight for digit, weight in zip(pis_digits, WEIGHTS))
    check_digit = 11 - (pis_sum % 11)

    return 0 if check_digit in [10, 11] else check_digit
