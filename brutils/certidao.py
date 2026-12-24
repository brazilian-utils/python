import re
from typing import Literal, get_args

from brutils._internals import SEPARATORS, _apply_mask, _only_digits
from brutils.schemas.certidao import CertidaoInfo

CERTIDAO_LENGTH = 32
CERTIDAO_SERVICE_CODE = "55"
CERTIDAO_REGEX = re.compile(
    SEPARATORS.join(f"[0-9]{{{size}}}" for size in (6, 2, 2, 4, 1, 5, 3, 7, 2))
)

CertidaoType = Literal[
    "birth",
    "marriage",
    "religious-marriage",
    "death",
    "stillbirth",
    "banns",
    "other",
    "emancipation",
    "interdiction",
]

# The position of each type is its digit in the matrícula, starting from 1.
CERTIDAO_TYPES: tuple[str, ...] = get_args(CertidaoType)

# FORMATTING
############


def format_certidao(certidao: str | int, pad: bool = False) -> str:
    """
    Formats the matrícula of a certidão de registro civil into the printed mask
    of the norm.

    Args:
        certidao (str or int): The matrícula of the certidão.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_certidao("10453901552013100012021000012321")
        '104539 01 55 2013 1 00012 021 0000123 21'
    """
    return _apply_mask(
        _only_digits(certidao), "000000 00 00 0000 0 00000 000 0000000 00", pad
    )


def parse(certidao: str | int) -> str:
    """
    Removes the formatting characters of the matrícula of a certidão de
    registro civil and returns only the digits.

    Args:
        certidao (str or int): The matrícula of the certidão.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("104539 01 55 2013 1 00012 021 0000123 21")
        '10453901552013100012021000012321'
    """
    return _only_digits(certidao)[:CERTIDAO_LENGTH]


# OPERATIONS
############


def is_valid(certidao: str, accept: list[CertidaoType] | None = None) -> bool:
    """
    Validates the matrícula of a certidão de registro civil (nascimento,
    casamento, óbito and the other acts kept by a serventia de registro civil
    das pessoas naturais).

    Args:
        certidao (str): The matrícula of the certidão.
        accept (list[str], optional): The types of certidão to accept: "birth",
            "marriage", "religious-marriage", "death", "stillbirth", "banns",
            "other", "emancipation" and "interdiction". Accepts all by default.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("10453901552013100012021000012321")
        True
        >>> is_valid(
        ...     "10453901552013100012021000012321",
        ...     accept=["death"],
        ... )
        False
    """
    if not isinstance(certidao, str) or not CERTIDAO_REGEX.fullmatch(
        certidao.strip()
    ):
        return False

    digits = _only_digits(certidao)

    if digits[8:10] != CERTIDAO_SERVICE_CODE or digits[14] == "0":
        return False

    first = _checksum(digits[:30])
    second = _checksum(f"{digits[:30]}{first}")

    if digits[30:] != f"{first}{second}":
        return False

    return (
        not isinstance(accept, list)
        or CERTIDAO_TYPES[int(digits[14]) - 1] in accept
    )


def get_certidao_info(certidao: str) -> CertidaoInfo | None:
    """
    Splits the matrícula of a certidão de registro civil into its fields.

    Args:
        certidao (str): The matrícula of the certidão.

    Returns:
        CertidaoInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_certidao_info("10453901552013100012021000012321")
        {'registry_cns': '104539',
         'acervo': '01',
         'service': '55',
         'year': 2013,
         'type': 'birth',
         'type_code': 1,
         'book': '00012',
         'page': '021',
         'term': '0000123',
         'check_digits': '21'}
    """
    if not is_valid(certidao):
        return None

    digits = _only_digits(certidao)
    type_code = int(digits[14])

    return {
        "registry_cns": digits[:6],
        "acervo": digits[6:8],
        "service": digits[8:10],
        "year": int(digits[10:14]),
        "type": CERTIDAO_TYPES[type_code - 1],
        "type_code": type_code,
        "book": digits[15:20],
        "page": digits[20:23],
        "term": digits[23:30],
        "check_digits": digits[30:],
    }


def _checksum(base: str) -> int:
    """
    Calculate the next check digit of a matrícula.

    Args:
        base (str): The digits before the check digit (30 or 31).

    Returns:
        int: The check digit.
    """
    remainder = (
        sum(
            int(digit) * ((CERTIDAO_LENGTH - len(base) + index) % 11)
            for index, digit in enumerate(base)
        )
        % 11
    )

    return 1 if remainder == 10 else remainder
