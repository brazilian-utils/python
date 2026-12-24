import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _load_data,
    _only_digits,
)
from brutils.schemas.nbs import Nbs

NBS_LENGTH = 9
NBS_REGEX = re.compile(
    SEPARATORS.join(["[0-9]", "[0-9]{4}", "[0-9]{2}", "[0-9]{2}"])
)

# FORMATTING
############


def format_nbs(nbs: str | int, pad: bool = False) -> str:
    """
    Formats an NBS code.

    Args:
        nbs (str or int): The NBS code.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_nbs("101011100")
        '1.0101.11.00'
    """
    return _apply_mask(_only_digits(nbs), "0.0000.00.00", pad)


def parse(nbs: str | int) -> str:
    """
    Removes the formatting characters of an NBS code and returns only the
    digits.

    Args:
        nbs (str or int): The NBS code.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("1.0101.11.00")
        '101011100'
    """
    return _only_digits(nbs)[:NBS_LENGTH]


# OPERATIONS
############


def is_valid(nbs: str | int) -> bool:
    """
    Checks whether an NBS code exists in the official NBS 2.0 table.

    Args:
        nbs (str or int): The NBS code.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("1.0101.11.00")
        True
        >>> is_valid("9.9999.99.99")
        False
    """
    if not _is_code(nbs):
        return False

    code = str(nbs).strip()

    return NBS_REGEX.fullmatch(code) is not None and _only_digits(
        code
    ) in _load_data("nbs")


def get_nbs(nbs: str | int) -> Nbs | None:
    """
    Looks up an NBS code in the official NBS 2.0 table.

    Args:
        nbs (str or int): The NBS code.

    Returns:
        Nbs or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_nbs("1.0101.12.00")
        {'code': '101011200',
         'description': 'Serviços de construção de edificações '
                        'residenciais com mais de dois pavimentos'}
    """
    if not is_valid(nbs):
        return None

    code = _only_digits(nbs)

    return {"code": code, "description": _load_data("nbs")[code]}
