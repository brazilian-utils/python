import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _only_digits,
    _random_digits,
)
from brutils.schemas.voter_id import VoterIdInfo

VOTER_ID_LENGTH = 12
VOTER_ID_REGEX = re.compile(
    rf"{SEPARATORS}(?:(?:[0-9]{{1,4}}{SEPARATORS})?[0-9]{{4}}|[0-9]{{1,3}})"
    rf"{SEPARATORS}[0-9]{{2}}{SEPARATORS}[0-9]{{2}}{SEPARATORS}"
)

# "ZZ" is for the voters who live abroad.
UF_CODES = {
    "SP": "01",
    "MG": "02",
    "RJ": "03",
    "RS": "04",
    "BA": "05",
    "PR": "06",
    "CE": "07",
    "PE": "08",
    "SC": "09",
    "GO": "10",
    "MA": "11",
    "PB": "12",
    "PA": "13",
    "ES": "14",
    "PI": "15",
    "RN": "16",
    "AL": "17",
    "MT": "18",
    "MS": "19",
    "DF": "20",
    "SE": "21",
    "AM": "22",
    "RO": "23",
    "AC": "24",
    "AP": "25",
    "RR": "26",
    "TO": "27",
    "ZZ": "28",
}


def is_valid(voter_id: str) -> bool:
    """
    Checks whether a voter ID is valid. Spaces, dots, hyphens and slashes
    between the groups are accepted. The zeros on the left may be missing. It
    does not check if the document exists.

    Args:
        voter_id (str): The value to check.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("690847092828")
        True
        >>> is_valid("6908 4709 28 28")
        True
        >>> is_valid("123")
        False
    """
    if not isinstance(voter_id, str) or not VOTER_ID_REGEX.fullmatch(voter_id):
        return False

    # the voter id is composed of 3 parts, in this order:
    #   - sequential_number (8 digits)
    #   - federative_union (2 digits)
    #   - verifying digits (2 digits)
    digits = _only_digits(voter_id).zfill(VOTER_ID_LENGTH)
    sequential_number = _get_sequential_number(digits)
    federative_union = _get_federative_union(digits)

    if not _is_federative_union_valid(federative_union):
        return False

    vd1 = _calculate_vd1(sequential_number, federative_union)
    vd2 = _calculate_vd2(federative_union, vd1)

    return _get_verifying_digits(digits) == f"{vd1}{vd2}"


def _get_sequential_number(voter_id: str) -> str:
    """
    Returns the eight digits that represent the sequential number.

    Args:
        voter_id (str): string representing the voter id to be verified.

    Returns:
        str: eight-digit string representing the sequential number for the
             given voter id
    """

    return voter_id[:8]


def _get_federative_union(voter_id: str) -> str:
    """
    Returns the two digits that represent the federative union for the given
    voter id.

    Args:
        voter_id (str): string representing the voter id to be verified

    Returns:
        str: two-digits string representing the federative union for the given voter id
    """

    return voter_id[-4:-2]


def _get_verifying_digits(voter_id: str) -> str:
    """
    Returns the two verifying digits for the given voter id.

    Args:
        voter_id (str): string representing the voter id to be verified

    Returns:
        str: the two verifying digits for the given voter id
    """

    return voter_id[-2:]


def _is_federative_union_valid(federative_union: str) -> bool:
    """
    Check if the federative union is valid.

    Args:
        federative_union(str): federative union for the given voter id

    Returns:
        bool: True if the federative union is valid. False otherwise.
    """

    # valid federative unions: from '01' to '28'
    return federative_union in ["{:02d}".format(i) for i in range(1, 29)]


def _calculate_vd1(sequential_number: str, federative_union: str) -> int:
    """
    Calculate the first verifying digit.

    Args:
        sequential_number(str): sequential number sliced from the voter_id
        federative_union(str): federative union for the given voter id

    Returns:
        int: the expected value for the first verifying digit for the given
             voter id
    """

    # 2, 3, 4, 5, 6, 7, 8, 9
    x1, x2, x3, x4, x5, x6, x7, x8 = range(2, 10)

    sum = (
        (int(sequential_number[0]) * x1)
        + (int(sequential_number[1]) * x2)
        + (int(sequential_number[2]) * x3)
        + (int(sequential_number[3]) * x4)
        + (int(sequential_number[4]) * x5)
        + (int(sequential_number[5]) * x6)
        + (int(sequential_number[6]) * x7)
        + (int(sequential_number[7]) * x8)
    )

    rest = sum % 11
    vd1 = rest

    # edge case: rest == 0 and federative_union is SP or MG
    if rest == 0 and federative_union in ["01", "02"]:
        vd1 = 1

    # edge case: rest == 10, declare vd1 as zero
    if rest == 10:
        vd1 = 0

    return vd1


def _calculate_vd2(federative_union: str, vd1: int) -> int:
    """
    Calculate the second verifying digit.

    Args:
        federative_union(str): federative union for the given voter id
        vd1(int): first verifying digit calculated for the given voter id

    Returns:
        int: the expected value for the second verifying digit for the given
             voter id
    """

    x9, x10, x11 = 7, 8, 9

    sum = (
        (int(federative_union[0]) * x9)
        + (int(federative_union[1]) * x10)
        + (vd1 * x11)
    )

    rest = sum % 11
    vd2 = rest

    # edge case: if federative_union is "01" or "02" (for SP and MG) AND
    # rest == 0, declare vd2 as 1
    if federative_union in ["01", "02"] and rest == 0:
        vd2 = 1

    # edge case: rest == 10, declare vd2 as zero
    if rest == 10:
        vd2 = 0

    return vd2


def generate(federative_union: str = "ZZ") -> str:
    """
    Generates a random valid voter ID.

    Args:
        federative_union (str, optional): The code of the state. Defaults to
            "ZZ" (voters abroad), also used for an unknown code.

    Returns:
        str: A valid voter ID, without symbols.

    Example:
        >>> generate()
        "950125640248"
        >>> generate(federative_union="MG")
        "950125640248"
    """
    uf = (
        federative_union.strip().upper()
        if isinstance(federative_union, str)
        else ""
    )
    uf_code = UF_CODES.get(uf, UF_CODES["ZZ"])
    sequential_number = _random_digits(8)
    vd1 = _calculate_vd1(sequential_number, uf_code)
    vd2 = _calculate_vd2(uf_code, vd1)

    return f"{sequential_number}{uf_code}{vd1}{vd2}"


def format_voter_id(
    voter_id: str | int, pad: bool = False, obfuscate: bool = False
) -> str:
    """
    Formats a voter ID. An incomplete value is formatted as far as it goes, and
    the check digits are not verified.

    Args:
        voter_id (str or int): The value to format.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.
        obfuscate (bool, optional): Whether to hide digits with "*". Defaults
            to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_voter_id("690847092828")
        '6908 4709 28 28'
        >>> format_voter_id("6908470")
        '6908 470'
    """
    pattern = "***0 0000 00 **" if obfuscate else "0000 0000 00 00"

    return _apply_mask(_only_digits(voter_id), pattern, pad)


def parse(voter_id: str | int) -> str:
    """
    Removes the formatting characters of a voter ID and returns only the
    digits.

    Args:
        voter_id (str or int): The voter ID.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("6908 4709 28 28")
        '690847092828'
    """
    return _only_digits(voter_id)[:VOTER_ID_LENGTH]


def get_voter_id_info(voter_id: str) -> VoterIdInfo | None:
    """
    Reads the fields of a voter ID (título de eleitor).

    Args:
        voter_id (str): The voter ID.

    Returns:
        VoterIdInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_voter_id_info("1023 8501 06 71")
        {'sequential_number': '10238501',
         'federative_union': '06',
         'state_code': 'PR',
         'check_digits': '71'}
    """
    if not is_valid(voter_id):
        return None

    digits = _only_digits(voter_id).zfill(VOTER_ID_LENGTH)
    federative_union = digits[8:10]

    return {
        "sequential_number": digits[:8],
        "federative_union": federative_union,
        "state_code": next(
            (
                uf
                for uf, code in UF_CODES.items()
                if code == federative_union and uf != "ZZ"
            ),
            None,
        ),
        "check_digits": digits[10:],
    }
