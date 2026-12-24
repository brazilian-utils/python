import re

from brutils._internals import _is_repeated, _weighted_sum

# VIN: the chassis number of a vehicle, without the letters I, O and Q
VIN_REGEX = re.compile(r"[0-9A-HJ-NPR-Z]{17}", re.I | re.A)
VIN_WEIGHTS = [8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, 7, 6, 5, 4, 3, 2]
VIN_VALUES = str.maketrans("ABCDEFGHJKLMNPRSTUVWXYZ", "12345678123457923456789")
MODEL_YEAR_EXCLUDED = "UZ0"


def is_valid(vin: str, check_digit: bool = False) -> bool:
    """
    Checks whether a VIN (Vehicle Identification Number / chassi) is valid.

    Args:
        vin (str): The VIN (chassis number).
        check_digit (bool, optional): Whether to check the ninth character. Not
            every market uses it, and Brazil does not require it. Defaults to
            False.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("1HGCM82633A004352")
        True
        >>> is_valid("1HGCM82633A004353", check_digit=True)
        False
        >>> is_valid("1HGCM82643A004352", check_digit=True)
        False
    """
    if not isinstance(vin, str) or not VIN_REGEX.fullmatch(vin.strip()):
        return False

    vin = vin.strip().upper()

    if _is_repeated(vin):
        return False

    if not check_digit:
        return True

    remainder = _weighted_sum(vin.translate(VIN_VALUES), VIN_WEIGHTS) % 11

    return vin[9] not in MODEL_YEAR_EXCLUDED and vin[8] == (
        "X" if remainder == 10 else str(remainder)
    )
