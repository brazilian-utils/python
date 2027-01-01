import re
from datetime import date, datetime, timedelta
from random import choice, randint
from typing import Literal

from brutils._internals import (
    _apply_mask,
    _mod10,
    _mod11_remainder,
    _only_digits,
    _random_digits,
)
from brutils.schemas.boleto import BoletoInfo

# Layouts (Carta Circular Bacen 2.926/2000 and FEBRABAN "arrecadação"):
#   bank slip: 47 digits in the "linha digitável", 44 in the barcode
#   collection slip: 48 digits in the "linha digitável", 44 in the barcode
BARCODE_LENGTH = 44
BANK_LINE_LENGTH = 47
COLLECTION_LINE_LENGTH = 48
COLLECTION_PRODUCT = "8"
REAL_CURRENCY_CODE = "9"
# Boletos paid through the STR name the bank by its ISPB, not by a value.
ISPB_ONLY_PREFIX = "9880"

BOLETO_REGEX = re.compile(r"[0-9]+(?:[\s.\-/]+[0-9]+)*")

FACTOR_BASE_DATE = date(1997, 10, 7)
FACTOR_CYCLE = 9000

# FORMATTING
############


def format_boleto(boleto: str | int, pad: bool = False) -> str:
    """
    Formats a value as a Brazilian boleto.

    Args:
        boleto (str or int): The boleto, as "linha digitável" or barcode.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_boleto("00190000090114971860168524522114675860000102656")
        '00190.00009 01149.718601 68524.522114 6 75860000102656'
    """
    digits = _only_digits(boleto)

    if len(digits) == COLLECTION_LINE_LENGTH and digits.startswith(
        COLLECTION_PRODUCT
    ):
        return _apply_mask(digits, " ".join(["00000000000-0"] * 4), pad)

    return _apply_mask(
        digits, "00000.00000 00000.000000 00000.000000 0 00000000000000", pad
    )


def parse(boleto: str | int) -> str:
    """
    Removes the formatting characters of a boleto and returns only the digits.

    Args:
        boleto (str or int): The boleto, as "linha digitável" or barcode.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse(
        ...     "00190.00009 01149.718601 68524.522114 6 75860000102656",
        ... )
        '00190000090114971860168524522114675860000102656'
    """
    digits = _only_digits(boleto)

    if digits.startswith(COLLECTION_PRODUCT):
        return digits[:COLLECTION_LINE_LENGTH]

    return digits[:BANK_LINE_LENGTH]


# OPERATIONS
############


def is_valid(boleto: str) -> bool:
    """
    Checks whether a boleto number is valid.

    Accepts bank slips and collection slips (taxes and utility bills), as
    "linha digitável" or barcode.

    Args:
        boleto (str): The boleto, as "linha digitável" or barcode.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("00190000090114971860168524522114675860000102656")
        True
        >>> is_valid("00190000090114971860168524522114675860000102657")
        False
    """
    return _read_barcode(boleto) is not None


def get_boleto_info(
    boleto: str, reference_date: date | None = None
) -> BoletoInfo | None:
    """
    Extracts information from a boleto.

    "amount" is in cents. Collection slips ("arrecadação") also have "type",
    "segment", "value" (in reais) and "has_effective_value".

    Args:
        boleto (str): The boleto, as "linha digitável" or barcode.
        reference_date (date, optional): The date used to read the due date
            factor, which restarts every 9000 days. Defaults to today.

    Returns:
        BoletoInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_boleto_info("00190000090114971860168524522114675860000102656")
        {'amount': 102656,
         'expiration_date': datetime.date(2018, 7, 15),
         'bank_code': '001'}
        >>> get_boleto_info(
        ...     "846100000005246100291102005460339004695895061080",
        ... )
        {'amount': 2461,
         'expiration_date': None,
         'bank_code': '',
         'type': 'arrecadacao',
         'segment': 4,
         'value': 24.61,
         'has_effective_value': True}
    """
    barcode = _read_barcode(boleto)

    if barcode is None:
        return None

    # Only the line of a bank slip has 47 digits, even if its bank starts with 8.
    is_bank_line = len(_only_digits(boleto)) == BANK_LINE_LENGTH

    if barcode.startswith(COLLECTION_PRODUCT) and not is_bank_line:
        amount = int(barcode[4:15])

        return {
            "amount": amount,
            "expiration_date": None,
            "bank_code": "",
            "type": "arrecadacao",
            "segment": int(barcode[1]),
            "value": amount / 100,
            "has_effective_value": barcode[2] in "68",
        }

    info: BoletoInfo = {
        "amount": int(barcode[9:19]),
        "expiration_date": _get_expiration_date(
            int(barcode[5:9]), reference_date
        ),
        "bank_code": barcode[:3],
    }

    if barcode.startswith(ISPB_ONLY_PREFIX):
        info["amount"] = 0
        info["ispb"] = barcode[11:19]

    return info


def generate(type: Literal["bancario", "arrecadacao"] = "bancario") -> str:
    """
    Generates a valid random boleto number.

    Args:
        type (str, optional): "bancario" (default) or "arrecadacao" (taxes and
            utility bills).

    Returns:
        str: A valid random value.

    Example:
        >>> generate()
        "00190000090114971860168524522114675860000102656"
    """
    if type == "arrecadacao":
        identifier = choice("6789")
        head = f"{COLLECTION_PRODUCT}{randint(1, 7)}{identifier}"
        body = _random_digits(40)
        barcode = f"{head}{_collection_checksum(head + body, identifier)}{body}"

        return "".join(
            f"{block}{_collection_checksum(block, identifier)}"
            for block in _collection_blocks(barcode)
        )

    # Factor "0000" means a boleto without a due date.
    factor = choice(["0000", str(randint(1000, 9999))])
    bank_and_currency = _random_digits(3) + REAL_CURRENCY_CODE
    free_field = _random_digits(25)
    tail = factor + _random_digits(10)
    checksum = _bank_checksum(bank_and_currency + tail + free_field)
    fields = (
        bank_and_currency + free_field[:5],
        free_field[5:15],
        free_field[15:],
    )

    return (
        "".join(f"{field}{_mod10(field)}" for field in fields)
        + f"{checksum}{tail}"
    )


def _read_barcode(boleto: str) -> str | None:
    """
    Validate a boleto and convert it to the 44 digits of its barcode.

    Args:
        boleto (str): The "linha digitável" or the barcode, masked or not.

    Returns:
        str or None: The barcode, or None if the boleto is invalid.
    """
    if not isinstance(boleto, str) or not BOLETO_REGEX.fullmatch(
        boleto.strip()
    ):
        return None

    digits = _only_digits(boleto)

    if digits.startswith(COLLECTION_PRODUCT) and len(digits) in (
        BARCODE_LENGTH,
        COLLECTION_LINE_LENGTH,
    ):
        return _read_collection_barcode(digits)

    if len(digits) == BANK_LINE_LENGTH:
        for start, end in ((0, 9), (10, 20), (21, 31)):
            if int(digits[end]) != _mod10(digits[start:end]):
                return None

        barcode = (
            digits[:4]
            + digits[32:47]
            + digits[4:9]
            + digits[10:20]
            + digits[21:31]
        )
    elif len(digits) == BARCODE_LENGTH:
        barcode = digits
    else:
        return None

    is_ispb_only = (
        barcode.startswith(ISPB_ONLY_PREFIX) and barcode[5:11] == "000000"
    )

    if barcode[3] != REAL_CURRENCY_CODE and not is_ispb_only:
        return None

    if int(barcode[4]) != _bank_checksum(barcode[:4] + barcode[5:]):
        return None

    return barcode


def _read_collection_barcode(digits: str) -> str | None:
    """
    Validate a collection slip ("arrecadação") and return its barcode.

    Args:
        digits (str): The 48 digits of the line or the 44 of the barcode.

    Returns:
        str or None: The barcode, or None if the slip is invalid.
    """
    identifier = digits[2]

    if identifier not in "6789" or digits[1] in "08":
        return None

    barcode = digits

    if len(digits) == COLLECTION_LINE_LENGTH:
        fields = [digits[start : start + 12] for start in range(0, 48, 12)]

        if any(
            int(field[11]) != _collection_checksum(field[:11], identifier)
            for field in fields
        ):
            return None

        barcode = "".join(field[:11] for field in fields)

    checksum = _collection_checksum(barcode[:3] + barcode[4:], identifier)

    return barcode if int(barcode[3]) == checksum else None


def _collection_blocks(barcode: str) -> list[str]:
    """
    Split the barcode of a collection slip into its 4 blocks.

    Args:
        barcode (str): The 44 digits of the barcode.

    Returns:
        list[str]: The 4 blocks of 11 digits.
    """
    return [barcode[start : start + 11] for start in range(0, 44, 11)]


def _collection_checksum(digits: str, identifier: str) -> int:
    """
    Calculate a check digit of a collection slip.

    Args:
        digits (str): The digits to be checked.
        identifier (str): The value identifier: "6" and "7" use modulus 10,
            "8" and "9" use modulus 11.

    Returns:
        int: The check digit.
    """
    if identifier in "67":
        return _mod10(digits)

    remainder = _mod11_remainder(digits)

    if remainder < 2:
        return 0

    return 1 if remainder == 10 else 11 - remainder


def _bank_checksum(digits: str) -> int:
    """
    Calculate the general check digit of a bank slip.

    Args:
        digits (str): The barcode without its check digit.

    Returns:
        int: The check digit, from 1 to 9.
    """
    remainder = _mod11_remainder(digits)

    return 1 if remainder in (0, 1, 10) else 11 - remainder


def _get_expiration_date(
    factor: int, reference_date: date | None
) -> date | None:
    """
    Convert a due date factor to a date.

    The factor counts the days since 1997-10-07 and goes back to 1000 after
    9999 (the first time on 2025-02-22). FEBRABAN reads it inside a window
    that goes from 3000 days before to 5500 days after the current date.

    Args:
        factor (int): The due date factor.
        reference_date (date or None): The current date, today by default.

    Returns:
        date or None: The due date, or None if the boleto does not have one or
            if Python cannot represent it.
    """
    if factor < 1000:
        return None

    if isinstance(reference_date, datetime):
        reference_date = reference_date.date()
    elif not isinstance(reference_date, date):
        reference_date = date.today()

    reference = (reference_date - FACTOR_BASE_DATE).days
    cycle = max(0, (reference - factor) // FACTOR_CYCLE)
    candidates = [
        (cycle + step) * FACTOR_CYCLE + factor - reference for step in (0, 1)
    ]

    for distance in candidates:
        if -3000 <= distance <= 5500:
            break
    else:
        distance = min(candidates, key=abs)

    try:
        return reference_date + timedelta(days=distance)
    except OverflowError:
        return None
