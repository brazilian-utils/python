import random
import re
from itertools import chain
from string import ascii_uppercase, digits

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _only_alphanumeric,
    _only_digits,
)
from brutils.schemas.cnpj import CnpjInfo

CNPJ_RE = re.compile(r"[A-Z0-9]{12}[0-9]{2}")
MASKED_CNPJ_REGEX = re.compile(
    SEPARATORS.join([f"[0-9A-Z]{{{size}}}" for size in (2, 3, 3, 4)])
    + f"{SEPARATORS}[0-9]{{2}}",
    re.I | re.A,
)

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
    cnpj: str, pad: bool = False, obfuscate: bool = False
) -> str | None:
    """
    Formats a CNPJ (Brazilian Company Registration Number) string for visual
    display.

    This function takes a CNPJ string as input, validates its format, and
    formats it with standard visual aid symbols for display purposes.

    Args:
        cnpj (str): The CNPJ string to be formatted for display.
        pad (bool, optional): Whether to add the zeros missing on the left.
        obfuscate (bool, optional): Whether to hide digits with "*".

    Returns:
        str: The formatted CNPJ with visual aid symbols if it's valid,
             None if it's not valid.

    Example:
        >>> format_cnpj("03560714000142")
        '03.560.714/0001-42'
        >>> format_cnpj("98765432100100")
        None
    """
    if pad and isinstance(cnpj, str) and cnpj.isdigit():
        cnpj = cnpj.zfill(14)

    if not is_valid(cnpj):
        return None

    return _apply_mask(
        cnpj, "**.000.000/0000-**" if obfuscate else "00.000.000/0000-00"
    )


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


def is_valid(cnpj: str, version: int | None = None) -> bool:
    """
    Returns whether or not the verifying checksum digits of the given `cnpj`
    match its base number.

    This function does not verify the existence of the CNPJ; it only
    validates the format of the string.

    Args:
        cnpj (str): The CNPJ to be validated, a 14-digit string
        version (int, optional): 1 to accept only the numeric CNPJ, 2 to accept
            the alphanumeric one too. With it, spaces, dots, hyphens and
            slashes between the groups are accepted.

    Returns:
        bool: True if the checksum digits match the base number,
              False otherwise.

    Example:
        >>> is_valid("03560714000142")
        True
        >>> is_valid("00111222000133")
        False
        >>> is_valid("12.ABC.345/01DE-35", version=2)
        True
        >>> is_valid("12.ABC.345/01DE-35", version=1)
        False
    """

    if version is not None:
        if not isinstance(cnpj, str) or not MASKED_CNPJ_REGEX.fullmatch(
            cnpj.strip()
        ):
            return False

        clean_cnpj = _only_alphanumeric(cnpj)

        return (version == 2 or clean_cnpj.isdigit()) and validate(clean_cnpj)

    return isinstance(cnpj, str) and validate(cnpj)


def generate(branch: int | str = 1, alphanumeric: bool = False) -> str:
    """
    Generates a random valid CNPJ string. An optional branch number parameter
    can be given; it defaults to 1. Use alphanumeric=True to generate a CNPJ
    whose first 12 characters may contain digits and uppercase letters.

    Args:
        branch (int | str): An optional branch number to be included in the
            CNPJ. Alphanumeric branch values are accepted only with
            alphanumeric=True.
        alphanumeric (bool): Whether the generated CNPJ should be
            alphanumeric.

    Returns:
        str: A randomly generated valid CNPJ string.

    Example:
        >>> generate()
        "30180536000105"
        >>> generate(1234)
        "01745284123455"
        >>> generate(branch="AB12", alphanumeric=True)
        "NX9K79E2AB1200"
    """
    final_branch = str(branch)[:4].zfill(4)

    character_choices = digits + ascii_uppercase if alphanumeric else digits
    cnpj_base = "".join(random.sample(character_choices, 8)) + final_branch

    return cnpj_base + _checksum(cnpj_base)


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
    if not isinstance(cnpj, str) or not MASKED_CNPJ_REGEX.fullmatch(
        cnpj.strip()
    ):
        return None

    clean_cnpj = _only_alphanumeric(cnpj)

    if (
        not is_valid(clean_cnpj)
        or len(set(clean_cnpj)) == 1
        or (version != 2 and not clean_cnpj.isdigit())
    ):
        return None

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
