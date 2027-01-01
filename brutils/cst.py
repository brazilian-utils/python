import re
from typing import Literal

from brutils._internals import SEPARATORS, _is_code, _only_digits

CST_REGEX = re.compile(rf"[0-9]{{2}}|[0-9]{SEPARATORS}[0-9]{{2}}")

ICMS_CODES = "00 02 10 15 20 30 40 41 50 51 53 60 61 70 90".split()
IPI_CODES = "00 01 02 03 04 05 49 50 51 52 53 54 55 99".split()
PIS_COFINS_CODES = (
    "01 02 03 04 05 06 07 08 09 49 50 51 52 53 54 55 56 60 61 62 63 64 65 66 "
    "67 70 71 72 73 74 75 98 99"
).split()


def is_valid(
    cst: str | int, tax: Literal["icms", "ipi", "pis", "cofins"] | None = None
) -> bool:
    """
    Checks whether a CST code is valid for a given tax.

    Args:
        cst (str or int): The CST code.
        tax (str, optional): "icms", "ipi", "pis" or "cofins". Accepts the
            codes of any of them by default.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("110")
        True
        >>> is_valid("49", tax="icms")
        False
    """
    if not _is_code(cst):
        return False

    code = str(cst).strip()

    # A single digit is a number that lost the zeros of the 3-digit CST.
    if re.fullmatch(r"[0-9]", code):
        code = code.zfill(3)

    if not CST_REGEX.fullmatch(code):
        return False

    digits = _only_digits(code)

    if isinstance(tax, str) and tax in VALIDATORS:
        return VALIDATORS[tax](digits)

    return any(validator(digits) for validator in VALIDATORS.values())


def _is_valid_icms(digits: str) -> bool:
    # The ICMS may start with the origin of the goods (Tabela A), from 0 to 8.
    return digits[-2:] in ICMS_CODES and (len(digits) == 2 or digits[0] != "9")


def _is_valid_ipi(digits: str) -> bool:
    return digits in IPI_CODES


def _is_valid_pis_cofins(digits: str) -> bool:
    return digits in PIS_COFINS_CODES


VALIDATORS = {
    "icms": _is_valid_icms,
    "ipi": _is_valid_ipi,
    "pis": _is_valid_pis_cofins,
    "cofins": _is_valid_pis_cofins,
}
