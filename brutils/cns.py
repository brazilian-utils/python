import re
from random import randint

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _only_digits,
    _weighted_sum,
)

# CNS numbers are 15 digits long. The check digit(s) are calculated as a
# weighted sum of the digits, using decreasing weights starting at 15.
WEIGHTS = list(range(15, 0, -1))

CNS_LENGTH = 15

CNS_REGEX = re.compile(SEPARATORS.join(["[0-9]{3}"] + ["[0-9]{4}"] * 3))


# FORMATTING
############


def remove_symbols(cns: str) -> str:
    """
    Remove formatting symbols from a CNS.

    This function takes a CNS (Cartão Nacional de Saúde) string with
    formatting symbols and returns a cleaned version with no symbols.

    Args:
        cns (str): A CNS string that may contain formatting symbols.

    Returns:
        str: A cleaned CNS string with no formatting symbols.

    Example:
        >>> remove_symbols("898 0032 6314 4970")
        '898003263144970'
        >>> remove_symbols("898003263144970")
        '898003263144970'
    """
    return cns.replace(" ", "").replace(".", "").replace("-", "")


def format_cns(cns: str | int, pad: bool = False) -> str:
    """
    Formats a CNS (Cartão Nacional de Saúde) in groups of 3, 4, 4 and 4 digits.

    Args:
        cns (str or int): The CNS.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cns("161243374450004")
        '161 2433 7445 0004'
        >>> format_cns("1612")
        '161 2'
    """
    return _apply_mask(_only_digits(cns), "000 0000 0000 0000", pad)


def parse(cns: str | int) -> str:
    """
    Removes the formatting characters of a CNS and returns only the digits.

    Args:
        cns (str or int): The CNS.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("161 2433 7445 0004")
        '161243374450004'
    """
    return _only_digits(cns)[:CNS_LENGTH]


# OPERATIONS
############


def _definitive_suffix(base: str) -> str:
    """
    Return the four-character suffix of a definitive CNS, derived from its
    first eleven digits: the three-digit segment ("000", or "001" in the
    special case) followed by the check digit.

    It is used by both `is_valid` and `_generate_definitive`, so validating
    and generating a definitive CNS follow the same rule.

    Args:
        base (str): The first eleven digits of a definitive CNS (starting
            with 1 or 2).

    Returns:
        str: A four-character string with the segment and the check digit.

    Example:
        >>> _definitive_suffix("16124337445")
        '0004'
    """

    soma = _weighted_sum(base, WEIGHTS)
    resto = soma % 11
    dv = 11 - resto

    if dv == 11:
        dv = 0
        seq = "000"
    elif dv == 10:
        # Special case: recalculate with an offset of 2 and mark the
        # sequence segment accordingly.
        soma += 2
        dv = 11 - (soma % 11)
        seq = "001"
    else:
        seq = "000"

    return f"{seq}{dv}"


def is_valid(cns: str | int) -> bool:
    """
    Returns whether or not the given `CNS` is valid.

    It does not verify if the CNS actually exists. A definitive CNS starts
    with 1 or 2, and a provisional one with 7, 8 or 9.

    References:
        - https://gist.github.com/dudanogueira/7af722477c33bd4bb85843cf0e035b77
        - https://integracao.esusaps.bridge.ufsc.tech/v211/docs/algoritmo_CNS.html

    Args:
        cns (str or int): The CNS, with or without formatting.

    Returns:
        bool: True if CNS is valid, False otherwise.

    Example:
        >>> is_valid("161243374450004")
        True
        >>> is_valid("905 8856 1655 7480")
        True
        >>> is_valid("123456789012345")
        False
    """

    if not _is_code(cns) or not CNS_REGEX.fullmatch(str(cns).strip()):
        return False

    digits = _only_digits(cns)

    if digits[0] in "12":
        return digits[11:] == _definitive_suffix(digits[:11])

    return digits[0] in "789" and _weighted_sum(digits, WEIGHTS) % 11 == 0


def generate(is_final: bool = True) -> str:
    """
    Generate a random valid Brazilian CNS number.

    Args:
        is_final (bool): Whether to generate a "definitive" CNS (starting
            with 1 or 2) or a "provisional" one (starting with 7, 8 or 9).
            Defaults to True (definitive).

    Returns:
        str: A randomly generated valid CNS number as a string.

    Example:
        >>> generate()
        '161243374450004'
        >>> generate(is_final=False)
        '905885616557480'
    """

    return _generate_definitive() if is_final else _generate_provisional()


def _generate_definitive() -> str:
    """
    Generate a random valid "definitive" CNS (starting with 1 or 2).

    Returns:
        str: A randomly generated valid definitive CNS number as a string.
    """
    base = str(randint(1, 2)) + str(randint(0, 9999999999)).zfill(10)
    final = _definitive_suffix(base)
    return f"{base}{final}"


def _generate_provisional() -> str:
    """
    Generate a random valid "provisional" CNS (starting with 7, 8 or 9).

    Returns:
        str: A randomly generated valid provisional CNS number as a string.
    """
    while True:
        base = str(randint(7, 9)) + str(randint(0, 10**13 - 1)).zfill(13)
        dv = (11 - (_weighted_sum(base, WEIGHTS) % 11)) % 11

        # A check digit of 10 cannot be represented by a single digit, so
        # a new base must be generated in that (rare) case.
        if dv != 10:
            return f"{base}{dv}"
