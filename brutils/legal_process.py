import os
import re
from datetime import datetime
from random import choice, randint
from typing import Final

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _only_digits,
    _random_digits,
)
from brutils.schemas.legal_process import LegalProcessInfo

ROOT_DIR: Final[str] = os.path.dirname(os.path.abspath(__file__))
DATA_DIR: Final[str] = f"{ROOT_DIR}/data"
VALID_IDS_FILE: Final[str] = f"{DATA_DIR}/legal_process_ids.json"

LEGAL_PROCESS_LENGTH = 20
MAX_YEAR = 9999
LEGAL_PROCESS_REGEX = re.compile(
    SEPARATORS.join(f"[0-9]{{{size}}}" for size in (7, 2, 4, 1, 2, 4))
)

# Resolução CNJ 65/2008, art. 1, § 4 and § 5: the segment of the Judiciary
# and the numbers of its courts
SEGMENTS = {
    "1": ("supreme-federal-court", [0]),
    "2": ("national-council-of-justice", [0]),
    "3": ("superior-court-of-justice", [0]),
    "4": ("federal", [*range(1, 7), 90]),
    "5": ("labor", [*range(0, 25), 90]),
    "6": ("electoral", [*range(0, 28)]),
    "7": ("military", [*range(0, 13)]),
    "8": ("state", [*range(1, 28)]),
    "9": ("state-military", [13, 21, 26]),
}

# FORMATTING
############


def remove_symbols(legal_process: str) -> str:
    """
    Removes specific symbols from a given legal process.

    This function takes a legal process as input and removes all occurrences
    of the '.' and '-' characters from it.

    Args:
        legal_process (str): A legal process containing symbols to be removed.

    Returns:
        str: The legal process string with the specified symbols removed.

    Example:
        >>> remove_symbols("123.45-678.901.234-56.7890")
        '12345678901234567890'
        >>> remove_symbols("9876543-21.0987.6.54.3210")
        '98765432109876543210'
    """

    return legal_process.replace(".", "").replace("-", "")


def format_legal_process(
    legal_process_id: str | int, pad: bool = False
) -> str | None:
    """
    Format a legal process ID into a standard format.

    Args:
        legal_process_id (str or int): A 20-digits string representing the
                                       legal process ID.
        pad (bool, optional): Whether to add the zeros missing on the left.
                              Symbols and integers are accepted then. Defaults
                              to False.

    Returns:
        str: The formatted legal process ID or None if the input is invalid.

    Example:
        >>> format_legal_process("12345678901234567890")
        '1234567-89.0123.4.56.7890'
        >>> format_legal_process("98765432109876543210")
        '9876543-21.0987.6.54.3210'
        >>> format_legal_process("123")
        None
        >>> format_legal_process("2080-25.2012.5.15.0049", pad=True)
        '0002080-25.2012.5.15.0049'
    """

    if pad:
        return _apply_mask(
            _only_digits(legal_process_id), "0000000-00.0000.0.00.0000", pad
        )

    if legal_process_id.isdigit() and len(legal_process_id) == 20:
        capture_fields = r"(\d{7})(\d{2})(\d{4})(\d)(\d{2})(\d{4})"
        include_chars = r"\1-\2.\3.\4.\5.\6"

        return re.sub(capture_fields, include_chars, legal_process_id)

    return None


def parse(legal_process_id: str | int) -> str:
    """
    Removes the formatting characters of a court case number and returns only
    the digits.

    Args:
        legal_process_id (str or int): The legal process number.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("0002080-25.2012.5.15.0049")
        '00020802520125150049'
    """
    return _only_digits(legal_process_id)[:LEGAL_PROCESS_LENGTH]


# OPERATIONS
############


def is_valid(legal_process_id: str) -> bool:
    """
    Check if a legal process ID is valid.

    This function does not verify if the legal process ID is a real legal
    process ID; it only validates the format of the string.

    Args:
        legal_process_id (str): A digit-only string representing the legal
                                process ID.

    Returns:
        bool: True if the legal process ID is valid, False otherwise.

    Example:
        >>> is_valid("68476506120233030000")
        True
        >>> is_valid("51808233720233030000")
        True
        >>> is_valid("123")
        False
    """

    if not isinstance(legal_process_id, str):
        return False

    digits = remove_symbols(legal_process_id)

    return re.fullmatch("[0-9]{20}", digits) is not None and _is_consistent(
        digits
    )


def generate(year: int | None = None, orgao: int | None = None) -> str | None:
    """
    Generate a random legal process ID number.

    Args:
        year (int): The year for the legal process ID (default is the current
                    year).
                    The year should not be in the past
        orgao (int): The organization code (1-9) for the legal process ID
                     (default is random).

    Returns:
        str: A randomly generated legal process ID.
             None if one of the arguments is invalid.

    Example:
        >>> generate(2027, 5)
        '66026995620275040282'
        >>> generate()
        '97551944720262020000'
        >>> generate(2022, 10)
        None
    """

    current_year = datetime.now().year

    if year is None:
        year = current_year

    if orgao is None:
        orgao = randint(1, 9)

    if (
        not isinstance(year, int)
        or not current_year <= year <= MAX_YEAR
        or not isinstance(orgao, int)
        or str(orgao) not in SEGMENTS
    ):
        return None

    sequential_number = _random_digits(7)
    _, tribunals = SEGMENTS[str(orgao)]
    rest = f"{year}{orgao}{choice(tribunals):02d}{_random_digits(4)}"

    return sequential_number + _checksum(int(sequential_number + rest)) + rest


def get_legal_process_info(legal_process_id: str) -> LegalProcessInfo | None:
    """
    Reads the fields of a processo jurídico number (NNNNNNN-DD.AAAA.J.TR.OOOO).

    Args:
        legal_process_id (str): The legal process number.

    Returns:
        LegalProcessInfo or None: The data, or None if the value is invalid or
            not found.

    Example:
        >>> get_legal_process_info("0002080-25.2012.5.15.0049")
        {'sequential_number': '0002080',
         'check_digits': '25',
         'year': 2012,
         'segment': 'labor',
         'segment_code': '5',
         'tribunal_code': '15',
         'origin_unit': '0049'}
    """
    if not isinstance(
        legal_process_id, str
    ) or not LEGAL_PROCESS_REGEX.fullmatch(legal_process_id.strip()):
        return None

    digits = _only_digits(legal_process_id)

    if not _is_consistent(digits):
        return None

    segment, _ = SEGMENTS[digits[13]]

    return {
        "sequential_number": digits[:7],
        "check_digits": digits[7:9],
        "year": int(digits[9:13]),
        "segment": segment,
        "segment_code": digits[13],
        "tribunal_code": digits[14:16],
        "origin_unit": digits[16:],
    }


def _is_consistent(digits: str) -> bool:
    """
    Check the tribunal and the check digits of a legal process ID.

    Args:
        digits (str): The 20 digits of the legal process ID.

    Returns:
        bool: True if the tribunal exists in the segment and the check digits
            are right, False otherwise.
    """
    _, tribunals = SEGMENTS.get(digits[13], ("", []))

    return (
        int(digits[14:16]) in tribunals
        and _checksum(int(digits[:7] + digits[9:])) == digits[7:9]
    )


def _checksum(basenum: int) -> str:
    """
    Checksum to compute the verification digit for a Legal Process ID number.
    `basenum` needs to be a digit without the verification id.

    Args:
        basenum (int): The base number for checksum calculation.

    Returns:
        str: The checksum value as a string.

    Example:
        >>> _checksum(1234567)
        '51'
        >>> _checksum(9876543)
        '89'
    """

    return str(98 - ((int(basenum) * 100) % 97)).zfill(2)
