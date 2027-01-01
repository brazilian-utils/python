import re

from brutils._internals import _is_code, _is_repeated, _mod10, _only_digits

CREDIT_CARD_REGEX = re.compile(r"[0-9]+(?:[\s.\-/]+[0-9]+)*")


def is_valid(credit_card: str | int) -> bool:
    """
    Validates a payment card number (credit or debit) with the Luhn algorithm.

    Args:
        credit_card (str or int): The card number.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("4111 1111 1111 1111")
        True
        >>> is_valid("4111 1111 1111 1112")
        False
    """
    if not _is_code(credit_card) or not CREDIT_CARD_REGEX.fullmatch(
        str(credit_card).strip()
    ):
        return False

    digits = _only_digits(credit_card)

    return (
        12 <= len(digits) <= 19
        and not _is_repeated(digits)
        and _mod10(digits[:-1]) == int(digits[-1])
    )
