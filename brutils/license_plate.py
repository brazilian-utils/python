import re
from random import choice
from string import ascii_uppercase, digits
from typing import Literal

from brutils._internals import SEPARATORS, _only_alphanumeric

LICENSE_PLATE_REGEX = re.compile(
    rf"\s*[A-Za-z]{{3}}{SEPARATORS}[0-9A-Za-z]{{4}}\s*"
)

# The letters from A to J only come from the conversion of an old plate
# (Resolução CONTRAN 969/2022, Anexo II), so a new one does not have them.
NEW_MERCOSUL_LETTERS = "KLMNOPQRSTUVWXYZ"

# FORMATTING
############


def convert_to_mercosul(license_plate: str) -> str:
    """
    Converts a license plate in the old format (LLLNNNN) to the Mercosul one
    (LLLNLNN).

    Args:
        license_plate (str): The license plate.

    Returns:
        str: The Mercosul license plate, "" if the value is not a plate in the
            old format.

    Example:
        >>> convert_to_mercosul("ABC-4567")
        'ABC4F67'
        >>> convert_to_mercosul("ABC4F67")
        ''
    """
    if not _is_valid_old_format(license_plate):
        return ""

    plate = parse(license_plate)

    return f"{plate[:4]}{ascii_uppercase[int(plate[4])]}{plate[5:]}"


def format_license_plate(license_plate: str) -> str:
    """
    Formats a license plate. The old format has a hyphen, the Mercosul one does
    not. An incomplete value is formatted as far as it goes.

    Args:
        license_plate (str): The license plate.

    Returns:
        str: The formatted value, "" if it does not fit either format.

    Example:
        >>> format_license_plate("abc1234")
        'ABC-1234'
        >>> format_license_plate("abc1e34")
        'ABC1E34'
        >>> format_license_plate("abc12")
        'ABC-12'
        >>> format_license_plate("1234")
        ''
    """
    plate = parse(license_plate)
    letters, rest = plate[:3], plate[3:]

    if not re.fullmatch("[A-Z]{1,3}", letters):
        return ""

    if re.fullmatch("[0-9]{1,4}", rest):
        return f"{letters}-{rest}"

    return plate if re.fullmatch("([0-9][A-Z][0-9]{0,2})?", rest) else ""


def parse(license_plate: str) -> str:
    """
    Removes the formatting characters of a license plate and returns only the
    letters and digits, in upper case.

    Args:
        license_plate (str): The license plate.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("abc-1234")
        'ABC1234'
    """
    if not isinstance(license_plate, str):
        return ""

    return _only_alphanumeric(license_plate)[:7]


# OPERATIONS
############


def is_valid(
    license_plate: str,
    type: Literal["old_format", "mercosul", "LLLNNNN", "LLLNLNN"] | None = None,
) -> bool:
    """
    Checks whether a license plate is valid. Spaces, dots, hyphens and slashes
    between the letters and the rest are accepted. It does not check if the
    plate exists.

    Args:
        license_plate (str): The license plate.
        type (str, optional): "old_format" (or "LLLNNNN") or "mercosul" (or
            "LLLNLNN"). By default, both are accepted.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("ABC-1234")
        True
        >>> is_valid("abc4e67")
        True
        >>> is_valid("ABC1234", type="mercosul")
        False
        >>> is_valid("ABCD123")
        False
    """

    if type in ("old_format", "LLLNNNN"):
        return _is_valid_old_format(license_plate)
    if type in ("mercosul", "LLLNLNN"):
        return _is_valid_mercosul(license_plate)

    return _is_valid_old_format(license_plate) or _is_valid_mercosul(
        license_plate
    )


def remove_symbols(license_plate_number: str) -> str:
    """
    Removes the dash (-) symbol from a license plate string.

    Args:
        license_plate_number (str): A license plate number containing symbols to
                                    be removed.

    Returns:
        str | None: The license plate number with the specified symbols removed.

    Example:
        >>> remove_symbols("ABC-123")
        "ABC123"
        >>> remove_symbols("abc123")
        "abc123"
        >>> remove_symbols("ABCD123")
        "ABCD123"
    """

    return license_plate_number.replace("-", "")


def get_format(license_plate: str) -> str | None:
    """
    Return the format of a license plate. 'LLLNNNN' for the old pattern and
    'LLLNLNN' for the Mercosul one.

    Args:
        license_plate (str): A license plate string without symbols.

    Returns:
        str | None: The format of the license plate (LLLNNNN, LLLNLNN) or
             'None' if the format is invalid.

    Example:
        >>> get_format("abc1234")
        "LLLNNNN"
        >>> get_format("abc1d23")
        "LLLNLNN"
        >>> get_format("ABCD123")
        None
    """

    if _is_valid_old_format(license_plate):
        return "LLLNNNN"

    if _is_valid_mercosul(license_plate):
        return "LLLNLNN"

    return None


def generate(format: str = "LLLNLNN") -> str:
    """
    Generates a random valid license plate.

    Args:
        format (str, optional): "LLLNLNN" (default) for the Mercosul format,
            "LLLNNNN" for the old one. Any other value is the default.

    Returns:
        str: A valid license plate, without symbols.

    Example:
        >>> generate()
        "ABC1K23"
        >>> generate("LLLNNNN")
        "ABC1234"
    """
    if format != "LLLNNNN":
        format = "LLLNLNN"

    letters = [ascii_uppercase] * 3 + [NEW_MERCOSUL_LETTERS]

    return "".join(
        choice(letters.pop(0)) if char == "L" else choice(digits)
        for char in format
    )


def _is_valid_old_format(license_plate: str) -> bool:
    """
    Checks whether a string matches the old format of Brazilian license plate.

    Args:
        license_plate (str): The license plate, with the pattern 'LLLNNNN'.

    Returns:
        bool: True if the plate number is valid. False otherwise.
    """
    return _matches(license_plate, "[A-Z]{3}[0-9]{4}")


def _is_valid_mercosul(license_plate: str) -> bool:
    """
    Checks whether a string matches the Mercosul format of Brazilian license
    plate.

    Args:
        license_plate (str): The license plate, with the pattern 'LLLNLNN'.

    Returns:
        bool: True if the plate number is valid. False otherwise.
    """
    return _matches(license_plate, "[A-Z]{3}[0-9][A-Z][0-9]{2}")


def _matches(license_plate: str, pattern: str) -> bool:
    """
    Checks whether a license plate, without its separators, matches a pattern.

    Args:
        license_plate (str): The license plate.
        pattern (str): The regular expression.

    Returns:
        bool: True if it matches. False otherwise.
    """
    return (
        isinstance(license_plate, str)
        and LICENSE_PLATE_REGEX.fullmatch(license_plate) is not None
        and re.fullmatch(pattern, _only_alphanumeric(license_plate)) is not None
    )
