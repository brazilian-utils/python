from brutils._internals import (
    _apply_mask,
    _is_repeated,
    _only_digits,
    _random_digits,
    _weighted_sum,
)

CNH_LENGTH = 11


def format_cnh(
    cnh: str | int, pad: bool = False, obfuscate: bool = False
) -> str:
    """
    Formats a Brazilian CNH number.

    Args:
        cnh (str or int): The CNH.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.
        obfuscate (bool, optional): Whether to hide digits with "*". Defaults
            to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cnh("97625655678")
        '976256556-78'
        >>> format_cnh("97625655678", obfuscate=True)
        '***256556-**'
    """
    pattern = "***000000-**" if obfuscate else "000000000-00"

    return _apply_mask(_only_digits(cnh), pattern, pad)


def parse(cnh: str | int) -> str:
    """
    Removes the formatting characters of a CNH and returns only the digits.

    Args:
        cnh (str or int): The CNH.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("976256556-78")
        '97625655678'
    """
    return _only_digits(cnh)[:CNH_LENGTH]


def is_valid_cnh(cnh: str) -> bool:
    """
    Validates the registration number for the Brazilian CNH (Carteira Nacional de Habilitação) that was created in 2022.
    Previous versions of the CNH are not supported in this version.
    This function checks if the given CNH is valid based on the format and allowed characters,
    verifying the verification digits.

    Args:
        cnh (str): CNH string (symbols will be ignored).

    Returns:
        bool: True if CNH has a valid format.

    Examples:
        >>> is_valid_cnh("12345678901")
        False
        >>> is_valid_cnh("A2C45678901")
        False
        >>> is_valid_cnh("09770304734")
        True
        >>> is_valid_cnh("097703047-34")
        True
    """
    cnh = "".join(
        filter(str.isdigit, cnh)
    )  # clean the input and check for numbers only

    if not cnh:
        return False

    if len(cnh) != 11:
        return False

    # Reject sequences as "00000000000", "11111111111", etc.
    if cnh == cnh[0] * 11:
        return False

    return cnh[9:] == _calculate_check_digits(cnh[:9])


def generate() -> str:
    """
    Generates a valid random CNH.

    Returns:
        str: A valid random value.

    Example:
        >>> generate()
        "97625655678"
    """
    base = _random_digits(9)

    while _is_repeated(base):
        base = _random_digits(9)

    return base + _calculate_check_digits(base)


def _calculate_check_digits(base: str) -> str:
    """
    Calculate the check digits of a CNH.

    Args:
        base (str): The first 9 digits of the CNH.

    Returns:
        str: The 2 check digits. When the first remainder is 10, the first
            digit is 0 and 2 is subtracted from the second remainder.
    """
    first = _weighted_sum(base, range(9, 0, -1)) % 11
    second = _weighted_sum(base, range(1, 10)) % 11

    if first == 10:
        first = 0
        second = (second - 2) % 11

    return f"{first}{second % 10}"
