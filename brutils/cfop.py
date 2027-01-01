import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _load_data,
    _only_digits,
)
from brutils.schemas.cfop import Cfop

CFOP_LENGTH = 4
CFOP_REGEX = re.compile(SEPARATORS.join(["[0-9]", "[0-9]{3}"]))

# FORMATTING
############


def format_cfop(cfop: str | int, pad: bool = False) -> str:
    """
    Formats a CFOP code with the mask "N.NNN".

    Args:
        cfop (str or int): The CFOP code.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cfop("5102")
        '5.102'
    """
    return _apply_mask(_only_digits(cfop), "0.000", pad)


def parse(cfop: str | int) -> str:
    """
    Removes the formatting characters of a CFOP code and returns only the
    digits.

    Args:
        cfop (str or int): The CFOP code.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("5.102")
        '5102'
    """
    return _only_digits(cfop)[:CFOP_LENGTH]


# OPERATIONS
############


def is_valid(cfop: str | int) -> bool:
    """
    Checks whether a CFOP code exists in the official table.

    Args:
        cfop (str or int): The CFOP code.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("5.102")
        True
        >>> is_valid("5.100")
        False
    """
    if not _is_code(cfop):
        return False

    code = str(cfop).strip()

    return CFOP_REGEX.fullmatch(code) is not None and _only_digits(
        code
    ) in _load_data("cfop")


def get_cfop(cfop: str | int) -> Cfop | None:
    """
    Looks up a CFOP code in the official table.

    Args:
        cfop (str or int): The CFOP code.

    Returns:
        Cfop or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_cfop("5.102")
        {'code': '5102',
         'description': 'Venda de mercadoria adquirida ou recebida de '
                        'terceiros, ou qualquer venda de mercadoria '
                        'efetuada pelo MEI com exceção das saídas '
                        'classificadas nos códigos 5.501, 5.502, 5.504 e '
                        '5.505'}
    """
    if not is_valid(cfop):
        return None

    code = _only_digits(cfop)

    return {"code": code, "description": _load_data("cfop")[code]}
