import random
import re
from itertools import chain
from string import ascii_uppercase, digits

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_repeated,
    _only_alphanumeric,
    _only_digits,
)
from brutils.schemas.cnpj import CnpjInfo

CNPJ_RE = re.compile(r"[A-Z0-9]{12}[0-9]{2}")
CNPJ_REGEX = re.compile(
    SEPARATORS.join([f"[0-9A-Z]{{{size}}}" for size in (2, 3, 3, 4)])
    + f"{SEPARATORS}[0-9]{{2}}",
    re.I | re.A,
)

ROOT_LENGTH = 8
BRANCH_LENGTH = 4
MAX_BRANCH = 9999
UNASSIGNED_BRANCH = "0000"

# FORMATTING
############


def sieve(dirty: str) -> str:
    """
    Removes specific symbols from a CNPJ (Brazilian Company Registration
    Number) string.

    This function takes a CNPJ string as input and removes all occurrences of
    the '.', '/' and '-' characters from it.

    Args:
        cnpj (str): The CNPJ string containing symbols to be removed.

    Returns:
        str: A new string with the specified symbols removed.

    Example:
        >>> sieve("12.345/6789-01")
        "12345678901"
        >>> sieve("98/76.543-2101")
        "98765432101"

    .. note::
       This method should not be used in new code and is only provided for
       backward compatibility.
    """

    return re.sub(r"[\.\/\-]", "", dirty)


def remove_symbols(dirty: str) -> str:
    """
    This function is an alias for the `sieve` function, offering a more
    descriptive name.

    Args:
        dirty (str): The dirty string containing symbols to be removed.

    Returns:
        str: A new string with the specified symbols removed.

    Example:
        >>> remove_symbols("12.345/6789-01")
        "12345678901"
        >>> remove_symbols("98/76.543-2101")
        "98765432101"
    """

    return sieve(dirty)


def display(cnpj: str) -> str | None:
    """
    Will format an adequately formatted numbers-only CNPJ string,
    adding in standard formatting visual aid symbols for display.

    Formats a CNPJ (Brazilian Company Registration Number) string for
    visual display.

    This function takes a CNPJ string as input, validates its format, and
    formats it with standard visual aid symbols for display purposes.

    Args:
        cnpj (str): The CNPJ string to be formatted for display.

    Returns:
        str: The formatted CNPJ with visual aid symbols if it's valid,
             None if it's not valid.

    Example:
        >>> display("12345678901234")
        "12.345.678/9012-34"
        >>> display("98765432100100")
        "98.765.432/1001-00"

    .. note::
       This method should not be used in new code and is only provided for
       backward compatibility.
    """

    if not CNPJ_RE.fullmatch(cnpj):
        return None

    return "{}.{}.{}/{}-{}".format(
        cnpj[:2], cnpj[2:5], cnpj[5:8], cnpj[8:12], cnpj[12:]
    )


def format_cnpj(
    cnpj: str | int,
    pad: bool = False,
    obfuscate: bool = False,
    version: int = 1,
) -> str:
    """
    Formats a CNPJ. An incomplete value is formatted as far as it goes, and the
    check digits are not verified.

    Args:
        cnpj (str or int): The value to format.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.
        obfuscate (bool, optional): Whether to hide digits with "*". Defaults
            to False.
        version (int, optional): 1 (default) for the numeric CNPJ, 2 to accept
            the alphanumeric one too.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cnpj("03560714000142")
        '03.560.714/0001-42'
        >>> format_cnpj("03560714")
        '03.560.714'
        >>> format_cnpj("12abc34501de35", version=2)
        '12.ABC.345/01DE-35'
    """
    value = _only_alphanumeric(cnpj) if version == 2 else _only_digits(cnpj)
    pattern = "**.000.000/0000-**" if obfuscate else "00.000.000/0000-00"

    return _apply_mask(value, pattern, pad)


def parse(cnpj: str | int, version: int = 1) -> str:
    """
    Removes the CNPJ formatting characters and returns the digits, or the
    letters and digits in upper case (version 2).

    Args:
        cnpj (str or int): The CNPJ.
        version (int, optional): 1 (default) for the numeric CNPJ, 2 to accept
            the alphanumeric one too.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("03.560.714/0001-42")
        '03560714000142'
        >>> parse("12.abc.345/01de-35", version=2)
        '12ABC34501DE35'
    """
    if version == 2:
        return _only_alphanumeric(cnpj)[:14]

    return _only_digits(cnpj)[:14]


# OPERATIONS
############


def validate(cnpj: str) -> bool:
    """
    Validates a CNPJ (Brazilian Company Registration Number) by comparing its
    verifying checksum digits to its base number.

    This function checks the validity of a CNPJ by comparing its verifying
    checksum digits to its base number. The input should be a string of digits
    with the appropriate length.

    Args:
        cnpj (str): The CNPJ to be validated.

    Returns:
        bool: True if the checksum digits match the base number,
              False otherwise.

    Example:
        >>> validate("03560714000142")
        True
        >>> validate("00111222000133")
        False

    .. note::
       This method should not be used in new code and is only provided for
       backward compatibility.
    """

    if not CNPJ_RE.fullmatch(cnpj) or len(set(cnpj)) == 1:
        return False

    return all(
        _hashdigit(cnpj, i + 13) == int(v) for i, v in enumerate(cnpj[12:])
    )


def is_valid(cnpj: str, version: int = 1) -> bool:
    """
    Checks whether a CNPJ is valid. Spaces, dots, hyphens and slashes between
    the groups are accepted. It does not check if the document exists.

    Args:
        cnpj (str): The value to check.
        version (int, optional): 1 (default) for the numeric CNPJ, 2 to accept
            the alphanumeric one too.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("03560714000142")
        True
        >>> is_valid("03.560.714/0001-42")
        True
        >>> is_valid("12ABC34501DE35")
        False
        >>> is_valid("12ABC34501DE35", version=2)
        True
    """
    if not isinstance(cnpj, str) or not CNPJ_REGEX.fullmatch(cnpj.strip()):
        return False

    clean_cnpj = _only_alphanumeric(cnpj)

    return (version == 2 or clean_cnpj.isdigit()) and validate(clean_cnpj)


def generate(version: int = 1, branch: int | None = None) -> str:
    """
    Generates a random valid CNPJ.

    Args:
        version (int, optional): 1 (default) for a numeric CNPJ, 2 for an
            alphanumeric one.
        branch (int, optional): The branch, from 1 to 9999. By default, or out
            of this range, it is random.

    Returns:
        str: A valid CNPJ, without symbols.

    Example:
        >>> generate()
        "34665388216107"
        >>> generate(branch=1234)
        "01745284123455"
        >>> generate(version=2)
        "NX9K79E2AB1200"
    """
    characters = digits + ascii_uppercase if version == 2 else digits
    has_branch = (
        isinstance(branch, int)
        and not isinstance(branch, bool)
        and 1 <= branch <= MAX_BRANCH
    )

    while True:
        root = "".join(random.choices(characters, k=ROOT_LENGTH))
        suffix = (
            str(branch)
            if has_branch
            else "".join(random.choices(characters, k=BRANCH_LENGTH))
        ).zfill(BRANCH_LENGTH)
        base = root + suffix

        if suffix != UNASSIGNED_BRANCH and not _is_repeated(base):
            return base + _checksum(base)


def get_cnpj_info(cnpj: str, version: int = 1) -> CnpjInfo | None:
    """
    Reads the root, branch and check digits of a CNPJ.

    Args:
        cnpj (str): The CNPJ.
        version (int, optional): 1 (default) for the numeric CNPJ, 2 to accept
            the alphanumeric one too.

    Returns:
        CnpjInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_cnpj_info("03.560.714/0001-42")
        {'root': '03560714',
         'branch': '0001',
         'check_digits': '42',
         'is_initial_headquarters': True}
    """
    if not is_valid(cnpj, version):
        return None

    clean_cnpj = _only_alphanumeric(cnpj)

    return {
        "root": clean_cnpj[:8],
        "branch": clean_cnpj[8:12],
        "check_digits": clean_cnpj[12:],
        "is_initial_headquarters": clean_cnpj[8:12] == "0001",
    }


def _hashdigit(cnpj: str, position: int) -> int:
    """
    Calculates the checksum digit at the given `position` for the provided
    `cnpj`. The input must contain all elements before `position`.

    Args:
        cnpj (str): The CNPJ for which the checksum digit is calculated.
        position (int): The position of the checksum digit to be calculated.

    Returns:
        int: The calculated checksum digit.

    Example:
        >>> _hashdigit("12345678901234", 13)
        3
        >>> _hashdigit("98765432100100", 14)
        9
    """

    weightgen = chain(range(position - 8, 1, -1), range(9, 1, -1))
    val = (
        sum(
            (ord(digit) - 48) * weight for digit, weight in zip(cnpj, weightgen)
        )
        % 11
    )
    return 0 if val < 2 else 11 - val


def _checksum(basenum: str) -> str:
    """
    Calculates the verifying checksum digits for a given CNPJ base number.

    This function computes the verifying checksum digits for a provided CNPJ
    base number. The `basenum` should be a digit-string of the appropriate
    length.

    Args:
        basenum (str): The base number of the CNPJ for which verifying checksum
                       digits are calculated.

    Returns:
        str: The verifying checksum digits.

    Example:
        >>> _checksum("123456789012")
        "30"
        >>> _checksum("987654321001")
        "41"
    """

    verifying_digits = str(_hashdigit(basenum, 13))
    verifying_digits += str(_hashdigit(basenum + verifying_digits, 14))
    return verifying_digits
