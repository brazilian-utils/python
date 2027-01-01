import re
from random import choice, randint
from string import ascii_uppercase
from typing import Literal

from brutils._internals import _only_alphanumeric

# The letters from A to J only come from the conversion of an old plate
# (Resolução CONTRAN 969/2022, Anexo II), so a new one does not have them.
NEW_MERCOSUL_LETTERS = "KLMNOPQRSTUVWXYZ"
MERCOSUL_LETTER_INDEX = 4

# FORMATTING
############


def convert_to_mercosul(license_plate: str) -> str | None:
    """
    Converts an old pattern license plate (LLLNNNN) to a Mercosul format
    (LLLNLNN).

    Args:
        license_plate (str): A string of proper length representing the
                             old pattern license plate.

    Returns:
        str | None: The converted Mercosul license plate (LLLNLNN) or
                       'None' if the input is invalid.

    Example:
        >>> convert_to_mercosul("ABC4567")
        'ABC4F67'
        >>> convert_to_mercosul("ABC4*67")
        None
    """
    if not _is_valid_old_format(license_plate):
        return None

    digits = [letter for letter in license_plate.upper()]
    digits[4] = chr(ord("A") + int(digits[4]))
    return "".join(digits)


def format_license_plate(license_plate: str) -> str | None:
    """
    Formats a license plate into the correct pattern.
    This function receives a license plate in any pattern (LLLNNNN or LLLNLNN)
    and returns a formatted version.

    Args:
        license_plate (str): A license plate string.

    Returns:
        str | None: The formatted license plate string or 'None' if the
                       input is invalid.

    Example:
        >>> format("ABC1234") # old format (contains a dash)
        'ABC-1234'
        >>> format("abc1e34") # mercosul format
        'ABC1E34'
        >>> format("ABC123")
        None
    """

    license_plate = license_plate.upper()
    if _is_valid_old_format(license_plate):
        return license_plate[0:3] + "-" + license_plate[3:]
    elif _is_valid_mercosul(license_plate):
        return license_plate.upper()

    return None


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
    Returns if a Brazilian license plate number is valid.
    It does not verify if the plate actually exists.

    Args:
        license_plate (str): The license plate number to be validated.
        type (str, optional): "old_format" (or "LLLNNNN") or "mercosul" (or
                    "LLLNLNN").
                    If not specified, checks for one or another.
    Returns:
        bool: True if the plate number is valid. False otherwise.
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


def generate(format: str = "LLLNLNN") -> str | None:
    """
    Generate a valid license plate in the given format. In case no format is
    provided, it will return a license plate in the Mercosul format.

    Args:
        format (str): The desired format for the license plate.
                      'LLLNNNN' for the old pattern or 'LLLNLNN' for the
                      Mercosul one. Default is 'LLLNLNN'

    Returns:
        str | None: A randomly generated license plate number or
             'None' if the format is invalid.

    Example:
        >>> generate()
        "ABC1D23"
        >>> generate(format="LLLNLNN")
        "ABC4D56"
        >>> generate(format="LLLNNNN")
        "ABC123"
        >>> generate(format="invalid")
        None
    """

    generated = ""

    format = format.upper()

    if format not in ("LLLNLNN", "LLLNNNN"):
        return None

    for index, char in enumerate(format):
        if char == "L":
            generated += choice(
                NEW_MERCOSUL_LETTERS
                if index == MERCOSUL_LETTER_INDEX
                else ascii_uppercase
            )
        else:
            generated += str(randint(0, 9))

    return generated


def _is_valid_old_format(license_plate: str) -> bool:
    """
    Checks whether a string matches the old format of Brazilian license plate.
    Args:
        license_plate (str): The desired format for the license plate.
                                pattern:'LLLNNNN'

    Returns:
        bool: True if the plate number is valid. False otherwise.

    """
    pattern = re.compile(r"^[A-Za-z]{3}[0-9]{4}$")
    return (
        isinstance(license_plate, str)
        and re.match(pattern, license_plate.strip()) is not None
    )


def _is_valid_mercosul(license_plate: str) -> bool:
    """
    Checks whether a string matches the old format of Brazilian license plate.
    Args:
        license_plate (str): The desired format for the license plate.
                            pattern:'LLLNLNN'

    Returns:
        bool: True if the plate number is valid. False otherwise.

    """
    if not isinstance(license_plate, str):
        return False

    license_plate = license_plate.upper().strip()
    pattern = re.compile(r"^[A-Z]{3}\d[A-Z]\d{2}$")
    return re.match(pattern, license_plate) is not None
