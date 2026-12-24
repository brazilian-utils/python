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
        >>> is_valid_cnh("98765432100")
        True
        >>> is_valid_cnh("987654321-00")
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

    # cast digits to list of integers
    digits: list[int] = [int(ch) for ch in cnh]
    first_verificator = digits[9]
    second_verificator = digits[10]

    if not _check_first_verificator(
        digits, first_verificator
    ):  # checking the 10th digit
        return False

    return _check_second_verificator(
        digits, second_verificator, first_verificator
    )  # checking the 11th digit


def generate() -> str:
    """
    Generates a valid random CNH.

    Returns:
        str: A valid random value.

    Example:
        >>> generate()
        "97625655678"
    """
    cnh = _random_digits(9)
    first = _weighted_sum(cnh, range(9, 0, -1)) % 11

    # When this remainder is 10, a correction applies to the second digit and
    # is_valid_cnh does not know it. Draw another number.
    while _is_repeated(cnh) or first == 10:
        cnh = _random_digits(9)
        first = _weighted_sum(cnh, range(9, 0, -1)) % 11

    second = _weighted_sum(cnh, range(1, 10)) % 11 % 10

    return f"{cnh}{first}{second}"


def _check_first_verificator(digits: list[int], first_verificator: int) -> bool:
    """
    Generates the first verification digit and uses it  to verify the 10th digit of the CNH
    """

    sum = 0
    for i in range(9):
        sum += digits[i] * (9 - i)

    sum = sum % 11
    result = 0 if sum > 9 else sum

    return result == first_verificator


def _check_second_verificator(
    digits: list[int], second_verificator: int, first_verificator: int
) -> bool:
    """
    Generates the second verification  and uses it to verify the 11th digit of the CNH
    """
    sum = 0
    for i in range(9):
        sum += digits[i] * (i + 1)

    result = sum % 11

    if first_verificator > 9:
        result = result + 9 if (result - 2) < 0 else result - 2

    if result > 9:
        result = 0

    return result == second_verificator
