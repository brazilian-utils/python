import random
import re
import string

from brutils._internals import _only_alphanumeric


def is_valid(passport: str) -> bool:
    """
    Checks whether a Brazilian passport number is valid: 2 letters and 6
    digits. Case and symbols are ignored. It does not check if the passport
    exists.

    Args:
        passport (str): The passport number.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("AB123456")
        True
        >>> is_valid("ab-123.456")
        True
        >>> is_valid("12345678")
        False
    """
    return (
        isinstance(passport, str)
        and re.fullmatch("[A-Z]{2}[0-9]{6}", _only_alphanumeric(passport))
        is not None
    )


def remove_symbols(passport: str) -> str:
    """
    Removes symbols ('-', '.', and whitespaces) from a passport number.

    This function takes a passport number string as input and removes all occurrences of
    the '.', '-', and whitespace characters from it.

    Args:
        passport (str): The string containing a passport number

    Returns:
        str: The passport numbers with dashes (-), dots (.), and whitespaces ( ) removed.

    Example:
        >>> remove_symbols("Ab123456")
        Ab123456
        >>> remove_symbols("Ab-123456")
        Ab123456
        >>> remove_symbols("Ab -. 123456")
        Ab123456
    """

    return "".join(filter(lambda c: c not in ".- ", passport))


def parse(passport: str) -> str:
    """
    Removes non-alphanumeric characters from a passport number, converts it to
    uppercase and caps it at 8 characters.

    Args:
        passport (str): The passport number.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("ab-123.456")
        'AB123456'
    """
    return _only_alphanumeric(passport)[:8] if isinstance(passport, str) else ""


def format_passport(passport: str) -> str:
    """
    Formats a Brazilian passport number: upper case, without symbols and with
    at most 8 characters.

    Args:
        passport (str): The passport number.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_passport("ab-123.456")
        'AB123456'
        >>> format_passport("ab12")
        'AB12'
    """
    return parse(passport)


def generate() -> str:
    """
    Generate a random valid Brazilian passport number string.

    This function generates a random Brazilian passport number string.

    Returns:
        str: A random valid passport number string.

    Example:
        >>> generate()
        "RY393097"
        >>> generate()
        "ZS840088"
    """

    letters = "".join(random.choices(string.ascii_uppercase, k=2))
    digits = "".join(random.choices(string.digits, k=6))

    return f"{letters}{digits}"
