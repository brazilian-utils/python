import re

from brutils._internals import SEPARATORS, _only_alphanumeric
from brutils.schemas.iban import IbanInfo

IBAN_LENGTH = 29
IBAN_PRINT_REGEX = re.compile(
    rf"[A-Za-z0-9]{{4}}(?:{SEPARATORS}[A-Za-z0-9]{{4}})*"
    rf"(?:{SEPARATORS}[A-Za-z0-9]{{1,3}})?"
)
# Country, check digits, ISPB, branch, account, account type and owner
IBAN_REGEX = re.compile(r"BR[0-9]{2}[0-9A-Z]{8}[0-9]{5}[0-9]{10}[A-Z][A-Z1-9]")

# FORMATTING
############


def format_iban(iban: str) -> str:
    """
    Formats an IBAN in the ISO 13616 print grouping, with blocks of 4
    characters.

    Args:
        iban (str): The IBAN.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_iban("BR1500000000000010932840814P2")
        'BR15 0000 0000 0000 1093 2840 814P 2'
    """
    if not isinstance(iban, str):
        return ""

    compact = parse(iban)

    return " ".join(
        compact[start : start + 4] for start in range(0, len(compact), 4)
    )


def parse(iban: str | int) -> str:
    """
    Removes IBAN formatting characters, upper-cases the result and returns the
    compact IBAN.

    Args:
        iban (str or int): The IBAN.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("BR15 0000 0000 0000 1093 2840 814P 2")
        'BR1500000000000010932840814P2'
    """
    return _only_alphanumeric(iban)[:IBAN_LENGTH]


# OPERATIONS
############


def is_valid(iban: str) -> bool:
    """
    Checks whether a Brazilian IBAN is valid.

    Args:
        iban (str): The IBAN.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("BR1500000000000010932840814P2")
        True
        >>> is_valid("BR1600000000000010932840814P2")
        False
    """
    if not isinstance(iban, str) or not IBAN_PRINT_REGEX.fullmatch(
        iban.strip()
    ):
        return False

    compact = _only_alphanumeric(iban)

    if not IBAN_REGEX.fullmatch(compact):
        return False

    # ISO 7064 modulus 97: letters become numbers (A = 10, ..., Z = 35).
    rearranged = compact[4:] + compact[:4]

    return int("".join(str(int(char, 36)) for char in rearranged)) % 97 == 1


def get_iban_info(iban: str) -> IbanInfo | None:
    """
    Splits a Brazilian IBAN into its fields.

    Args:
        iban (str): The IBAN.

    Returns:
        IbanInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_iban_info("BR1500000000000010932840814P2")
        {'country_code': 'BR',
         'check_digits': '15',
         'bank_ispb': '00000000',
         'branch': '00001',
         'account': '0932840814',
         'account_type': 'P',
         'owner': '2'}
    """
    if not is_valid(iban):
        return None

    compact = _only_alphanumeric(iban)

    return {
        "country_code": "BR",
        "check_digits": compact[2:4],
        "bank_ispb": compact[4:12],
        "branch": compact[12:17],
        "account": compact[17:27],
        "account_type": compact[27],
        "owner": compact[28],
    }
