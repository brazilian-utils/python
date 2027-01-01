from functools import lru_cache
from typing import Literal

from brutils._internals import _load_data, _only_alphanumeric, _only_digits
from brutils.schemas.bank import Bank

COMPE_LENGTH = 3
ISPB_LENGTH = 8


def get_banks() -> list[Bank]:
    """
    Returns every Brazilian bank with a compensation code (COMPE) from the STR
    (Sistema de Transferência de Reservas) participants list that Banco Central
    do Brasil publishes.

    The list is a copy inside the package: it does not access the network.

    Returns:
        list[Bank]: The code (COMPE), ISPB and name of each bank.

    Example:
        >>> get_banks()[0]
        {'code': '001', 'ispb': '00000000', 'name': 'Banco do Brasil S.A.'}
    """
    return [
        {"code": code, "ispb": ispb, "name": name}
        for code, ispb, name in _load_data("banks")
    ]


def get_bank_by_code(code: str | int) -> Bank | None:
    """
    Looks up a Brazilian bank by its compensation code (COMPE).

    Args:
        code (str or int): The COMPE code.

    Returns:
        Bank or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_bank_by_code("001")
        {'code': '001', 'ispb': '00000000', 'name': 'Banco do Brasil S.A.'}
    """
    digits = _only_digits(code)

    if not digits or len(digits) > COMPE_LENGTH:
        return None

    return _find("code", digits.zfill(COMPE_LENGTH))


def get_bank_by_ispb(ispb: str | int) -> Bank | None:
    """
    Looks up a Brazilian bank by its ISPB (Identificador do Sistema de
    Pagamentos Brasileiro), which may be alphanumeric.

    Args:
        ispb (str or int): The ISPB code, with 8 characters.

    Returns:
        Bank or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_bank_by_ispb("60701190")
        {'code': '341', 'ispb': '60701190', 'name': 'ITAÚ UNIBANCO S.A.'}
    """
    code = _only_alphanumeric(ispb)

    return _find("ispb", code.zfill(ISPB_LENGTH)) if code else None


@lru_cache(maxsize=None)
def _index(key: Literal["code", "ispb"]) -> dict[str, Bank]:
    """
    Index the banks by one of their fields. The first bank of the list wins.

    Args:
        key (str): "code" or "ispb".

    Returns:
        dict[str, Bank]: The banks by the value of the field.
    """
    return {bank[key]: bank for bank in reversed(get_banks())}


def _find(key: Literal["code", "ispb"], value: str) -> Bank | None:
    """
    Find a bank by one of its fields.

    Args:
        key (str): "code" or "ispb".
        value (str): The value to look for.

    Returns:
        Bank or None: A new copy of the bank, or None if there is none.
    """
    bank = _index(key).get(value)

    return bank.copy() if bank else None
