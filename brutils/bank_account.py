import re

from brutils._internals import (
    _load_data,
    _mod10,
    _mod11_remainder,
    _only_digits,
    _weighted_sum,
)

SANTANDER_WEIGHTS = [9, 7, 3, 1, 0, 0, 9, 7, 1, 3, 1, 9, 7, 3]
BANRISUL_WEIGHTS = [3, 2, 4, 7, 6, 5, 4, 3, 2]
HSBC_WEIGHTS = [8, 9, 2, 3, 4, 5, 6, 7, 8, 9]
CITIBANK_WEIGHTS = [11, 10, 9, 8, 7, 6, 5, 4, 3, 2]

VERHOEFF_MULTIPLICATION = [
    "0123456789",
    "1234067895",
    "2340178956",
    "3401289567",
    "4012395678",
    "5987604321",
    "6598710432",
    "7659821043",
    "8765932104",
    "9876543210",
]
VERHOEFF_PERMUTATION = [
    "0123456789",
    "1576283094",
    "5803796142",
    "8916043527",
    "9453126870",
    "4286573901",
    "2793806415",
    "7046913258",
]
VERHOEFF_INVERSE = "0432156789"

# Banks that do not publish the algorithm of their check digit.
STRUCTURE_ONLY_BANKS = (
    "077 085 102 136 197 208 212 290 318 323 336 380 403 623 655 707 748 756"
).split()


def is_valid(
    bank_code: str | None = None,
    agency: str | None = None,
    account: str | None = None,
    digit: str | None = None,
) -> bool:
    """
    Validates a Brazilian bank account.

    Banco do Brasil, Santander, Banrisul, Caixa, Bradesco, Nubank, Itaú, HSBC
    and Citibank have their own algorithm. The banks that do not publish one
    only have the format checked, and the others use the usual modulus 10 and
    11.

    Args:
        bank_code (str, optional): The COMPE code of the bank, with 3 digits.
        agency (str, optional): The branch, without its check digit.
        account (str, optional): The account, without its check digit.
        digit (str, optional): The check digit of the account.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("001", "1584", "00210169", "6")
        True
        >>> is_valid("001", "1584", "00210169", "7")
        False
    """
    if (
        not isinstance(bank_code, str)
        or not isinstance(agency, str)
        or not isinstance(account, str)
        or not isinstance(digit, str)
    ):
        return False

    bank_code = _only_digits(bank_code)
    agency = _only_digits(agency)
    account = _only_digits(account)
    digit = re.sub(r"[^0-9PX]", "", digit.upper())

    if (
        not 1 <= len(agency) <= 5
        or not 1 <= len(account) <= 13
        or not 1 <= len(digit) <= 2
        or not any(bank_code == bank[0] for bank in _load_data("banks"))
    ):
        return False

    if bank_code in STRUCTURE_ONLY_BANKS:
        return digit.isdigit() and len(digit) == 1

    if bank_code in BANK_RULES:
        agency_lengths, account_lengths, checksum = BANK_RULES[bank_code]

        return (
            len(agency) in agency_lengths
            and len(account) in account_lengths
            and digit in checksum(agency, account)
        )

    return digit in _generic(account, digit)


def _mod11(value: str, max_weight: int = 9) -> int:
    """
    Calculate a modulus 11 check digit, from 0 to 10.

    Args:
        value (str): The digits to be checked.
        max_weight (int, optional): The weight after which they restart at 2.

    Returns:
        int: The check digit. Each bank writes 10 in its own way.
    """
    return -_mod11_remainder(value, max_weight) % 11


# Each function below receives the agency and the account and returns the
# check digits the bank accepts.


def _banco_do_brasil(agency: str, account: str) -> list[str]:
    digit = _mod11(account)

    return ["X" if digit == 10 else str(digit)]


def _santander(agency: str, account: str) -> list[str]:
    total = sum(
        int(digit) * weight % 10
        for digit, weight in zip(f"{agency}00{account}", SANTANDER_WEIGHTS)
    )

    return [str(-total % 10)]


def _banrisul(agency: str, account: str) -> list[str]:
    remainder = _weighted_sum(account, BANRISUL_WEIGHTS) % 11

    return [{0: "0", 1: "6"}.get(remainder, str(11 - remainder))]


def _caixa(agency: str, account: str) -> list[str]:
    # Accounts with 12 digits may leave the agency out of the calculation.
    bases = [agency + account] + ([account] if len(account) == 12 else [])

    return [str(_mod11(base) % 10) for base in bases]


def _bradesco(agency: str, account: str) -> list[str]:
    digit = _mod11(account, 7)

    return ["P" if digit == 10 else str(digit)]


def _nubank(agency: str, account: str) -> list[str]:
    checksum = 0

    for index, digit in enumerate(reversed(str(int(account))), start=1):
        permuted = int(VERHOEFF_PERMUTATION[index % 8][int(digit)])
        checksum = int(VERHOEFF_MULTIPLICATION[checksum][permuted])

    return [VERHOEFF_INVERSE[checksum]]


def _itau(agency: str, account: str) -> list[str]:
    return [str(_mod10(agency + account))]


def _hsbc(agency: str, account: str) -> list[str]:
    return [str(_weighted_sum(agency + account, HSBC_WEIGHTS) % 11 % 10)]


def _citibank(agency: str, account: str) -> list[str]:
    remainder = _weighted_sum(account, CITIBANK_WEIGHTS) % 11

    return ["0" if remainder < 2 else str(11 - remainder)]


def _generic(account: str, digit: str) -> list[str]:
    # Other banks: the usual modulus 10 and modulus 11, with 1 or 2 digits.
    first = _mod10(account)

    if len(digit) == 2:
        return [f"{first}{_mod11(f'{account}{first}') % 10}"]

    mod11 = _mod11(account)

    return [str(first), str(mod11), "1" if mod11 in (0, 10) else str(mod11)]


# Bank code: (lengths of the agency, lengths of the account, algorithm)
BANK_RULES = {
    "001": ((4, 5), (8, 9, 10), _banco_do_brasil),
    "033": ((4,), (8,), _santander),
    "041": ((4,), (9,), _banrisul),
    "104": ((4,), (11, 12), _caixa),
    "237": ((4,), (7,), _bradesco),
    "260": ((4,), range(5, 14), _nubank),
    "341": ((4,), (5,), _itau),
    "399": ((4,), (6,), _hsbc),
    "745": ((4,), (10,), _citibank),
}
