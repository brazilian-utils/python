import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _load_data,
    _only_digits,
    _pad_code,
)
from brutils.schemas.cnae import Cnae

CNAE_LENGTH = 7
CNAE_REGEX = re.compile(SEPARATORS.join(["[0-9]{4}", "[0-9]", "[0-9]{2}"]))

# FORMATTING
############


def format_cnae(cnae: str | int, pad: bool = False) -> str:
    """
    Formats a CNAE subclass code.

    Args:
        cnae (str or int): The CNAE subclass code.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cnae("6201501")
        '6201-5/01'
    """
    return _apply_mask(_only_digits(cnae), "0000-0/00", pad)


def parse(cnae: str | int) -> str:
    """
    Removes the formatting characters of a CNAE code and returns only the
    digits.

    Args:
        cnae (str or int): The CNAE subclass code.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("6201-5/01")
        '6201501'
    """
    return _only_digits(cnae)[:CNAE_LENGTH]


# OPERATIONS
############


def is_valid(cnae: str | int) -> bool:
    """
    Checks whether a CNAE subclass code exists in the official CNAE-Subclasses
    2.3 table.

    Args:
        cnae (str or int): The CNAE subclass code.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("6201-5/01")
        True
        >>> is_valid("6201-5/99")
        False
    """
    if not _is_code(cnae):
        return False

    code = _pad_code(cnae, CNAE_LENGTH)

    return CNAE_REGEX.fullmatch(code) is not None and _only_digits(
        code
    ) in _load_data("cnae")


def get_cnae(cnae: str | int) -> Cnae | None:
    """
    Looks up a CNAE subclass code in the official CNAE-Subclasses 2.3 table.

    Args:
        cnae (str or int): The CNAE subclass code.

    Returns:
        Cnae or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_cnae("6201-5/01")
        {'code': '6201501',
         'description': 'DESENVOLVIMENTO DE PROGRAMAS DE COMPUTADOR SOB '
                        'ENCOMENDA'}
    """
    if not is_valid(cnae):
        return None

    code = _only_digits(_pad_code(cnae, CNAE_LENGTH))

    return {"code": code, "description": _load_data("cnae")[code]}
