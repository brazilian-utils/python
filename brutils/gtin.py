import re
from typing import Literal, get_args

from brutils.schemas.gtin import GtinInfo

GtinLength = Literal[8, 12, 13, 14]

GTIN_LENGTHS: tuple[int, ...] = get_args(GtinLength)
BRAZILIAN_PREFIXES = ("789", "790")
# Prefixes the GS1 keeps for internal use, such as weighed products
RESTRICTED_PREFIXES = ("02", "04", "2")
RESTRICTED_GTIN8_PREFIXES = ("0", "2")


def is_valid(gtin: str, lengths: list[GtinLength] | None = None) -> bool:
    """
    Checks whether a GTIN is valid.

    Args:
        gtin (str): The GTIN (barcode number).
        lengths (list[int], optional): The lengths to accept: 8, 12, 13 and 14.
            Accepts all by default.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("7890000000017")
        True
        >>> is_valid("7890000000017", lengths=[8])
        False
    """
    if not isinstance(gtin, str):
        return False

    digits = gtin.strip()

    if (
        not re.fullmatch(r"[0-9]+", digits)
        or int(digits) == 0
        or len(digits) not in GTIN_LENGTHS
        or (isinstance(lengths, list) and len(digits) not in lengths)
    ):
        return False

    return int(digits[-1]) == _checksum(digits[:-1])


def get_gtin_info(gtin: str) -> GtinInfo | None:
    """
    Reads the fields of a GTIN.

    Args:
        gtin (str): The GTIN (barcode number).

    Returns:
        GtinInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_gtin_info("17890000000014")
        {'type': 'GTIN-14',
         'length': 14,
         'prefix': '789',
         'is_brazilian': True,
         'is_restricted_circulation': False,
         'check_digit': 4}
    """
    if not is_valid(gtin):
        return None

    digits = gtin.strip()
    normalized = digits.zfill(14)
    is_gtin8 = normalized[1:6] == "00000"
    prefix = normalized[6:9] if is_gtin8 else normalized[1:4]

    return {
        "type": f"GTIN-{len(digits)}",
        "length": len(digits),
        "prefix": prefix,
        "is_brazilian": prefix in BRAZILIAN_PREFIXES,
        "is_restricted_circulation": prefix.startswith(
            RESTRICTED_GTIN8_PREFIXES if is_gtin8 else RESTRICTED_PREFIXES
        ),
        "check_digit": int(digits[-1]),
    }


def _checksum(base: str) -> int:
    """
    Calculate the GS1 check digit, also used by the ISBN-13.

    Args:
        base (str): The digits before the check digit.

    Returns:
        int: The check digit.
    """
    total = sum(
        int(digit) * (3 if index % 2 == 0 else 1)
        for index, digit in enumerate(reversed(base))
    )

    return -total % 10
