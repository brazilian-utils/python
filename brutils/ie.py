import re

from brutils._internals import _mod10, _only_alphanumeric, _only_digits

# IE: Inscrição Estadual. Each state has its own algorithm:
# http://www.sintegra.gov.br/insc_est.html

GO_PREFIXES = "10 11 15 20 21 22 23 24 25 26 27 28 29".split()
PE_LEGACY_WEIGHTS = [5, 4, 3, 2, 1, 9, 8, 7, 6, 5, 4, 3, 2]
SP_FIRST_WEIGHTS = [1, 3, 4, 5, 6, 7, 8, 10]
SP_SECOND_WEIGHTS = [3, 2, 10, 9, 8, 7, 6, 5, 4, 3, 2]


def is_valid(ie: str | None = None, uf: str | None = None) -> bool:
    """
    Checks whether a Brazilian state tax registration number (IE) is valid.

    Args:
        ie (str, optional): The state tax registration (inscrição estadual).
        uf (str, optional): The two-letter code of the state.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("01.349.541/474-57", "AC")
        True
        >>> is_valid("01.349.541/474-57", "SP")
        False
    """
    if not isinstance(ie, str) or not isinstance(uf, str):
        return False

    uf = uf.strip().upper()

    if uf not in VALIDATORS:
        return False

    # Only São Paulo has a letter, in the registration of rural producers.
    return VALIDATORS[uf](
        _only_alphanumeric(ie) if uf == "SP" else _only_digits(ie)
    )


def _sum(digits: str, weight: int, wrap: int | None = None) -> int:
    """
    Add up the digits multiplied by decreasing weights.

    Args:
        digits (str): The digits to be added up.
        weight (int): The weight of the first digit.
        wrap (int, optional): The weight that follows the weight 2.

    Returns:
        int: The weighted sum.
    """
    total = 0

    for digit in digits:
        total += int(digit) * weight
        weight -= 1

        if wrap is not None and weight == 1:
            weight = wrap

    return total


def _dv(total: int, modulus: int = 11) -> str:
    """
    Turn a weighted sum into a check digit.

    Args:
        total (int): The weighted sum.
        modulus (int, optional): 11 (default) or 10.

    Returns:
        str: The complement of the remainder, "0" when it has two digits.
    """
    digit = modulus - total % modulus

    return "0" if digit >= 10 else str(digit)


def _is_valid_default(ie: str, prefixes: tuple[str, ...] = ("",)) -> bool:
    # AM, CE, ES, PB, PI, SC and SE, and with a prefix AL, MA, MS and PA.
    return (
        len(ie) == 9
        and ie.startswith(prefixes)
        and ie[8] == _dv(_sum(ie[:8], 9))
    )


def _is_valid_ac_df(ie: str, prefixes: tuple[str, ...]) -> bool:
    if len(ie) != 13 or not ie.startswith(prefixes):
        return False

    first = _dv(_sum(ie[:11], 4, 9))
    second = _dv(_sum(ie[:11] + first, 5, 9))

    return ie[11:] == first + second


def _is_valid_al(ie: str) -> bool:
    return _is_valid_default(ie, ("24",)) and ie[2] in "03578"


def _is_valid_ap(ie: str) -> bool:
    if len(ie) != 9 or not ie.startswith("03"):
        return False

    number = int(ie[:8])
    extra, digit_for_11 = 0, 0

    if 3000001 <= number <= 3017000:
        extra = 5
    elif 3017001 <= number <= 3019022:
        extra, digit_for_11 = 9, 1

    digit = 11 - (extra + _sum(ie[:8], 9)) % 11

    return int(ie[8]) == {10: 0, 11: digit_for_11}.get(digit, digit)


def _is_valid_ba(ie: str) -> bool:
    if len(ie) not in (8, 9):
        return False

    modulus = 10 if ie[len(ie) - 8] in "0123458" else 11
    body = ie[:-2]
    # The second check digit is calculated before the first one.
    second = _dv(_sum(body, len(body) + 1), modulus)
    first = _dv(_sum(body + second, len(body) + 2), modulus)

    return ie[-2:] == first + second


def _is_valid_go(ie: str) -> bool:
    if len(ie) != 9 or ie[:2] not in GO_PREFIXES:
        return False

    number = int(ie[:8])

    if number == 11094402:
        return ie[8] in "01"

    total = _sum(ie[:8], 9)

    if total % 11 == 1:
        return ie[8] == ("1" if 10103105 <= number <= 10119997 else "0")

    return ie[8] == _dv(total)


def _is_valid_mg(ie: str) -> bool:
    if len(ie) != 13:
        return False

    first = str(_mod10(f"{ie[:3]}0{ie[3:11]}"))
    second = _dv(_sum(ie[:11] + first, 3, 11))

    return ie[11:] == first + second


def _is_valid_mt(ie: str) -> bool:
    if len(ie) not in (9, 11):
        return False

    ie = ie.zfill(11)

    return ie[10] == _dv(_sum(ie[:10], 3, 9))


def _is_valid_pe(ie: str) -> bool:
    if len(ie) == 14:
        total = sum(int(d) * w for d, w in zip(ie, PE_LEGACY_WEIGHTS))

        return int(ie[13]) == (11 - total % 11) % 10

    if len(ie) != 9:
        return False

    first = _dv(_sum(ie[:7], 8))
    second = _dv(_sum(ie[:7] + first, 9))

    return ie[7:] == first + second


def _is_valid_pr(ie: str) -> bool:
    if len(ie) != 10:
        return False

    first = _dv(_sum(ie[:8], 3, 7))
    second = _dv(_sum(ie[:8] + first, 4, 7))

    return ie[8:] == first + second


def _is_valid_rj(ie: str) -> bool:
    return len(ie) == 8 and ie[7] == _dv(_sum(ie[:7], 2, 7))


def _is_valid_rn(ie: str) -> bool:
    return (
        len(ie) in (9, 10)
        and ie.startswith("20")
        and ie[-1] == _dv(_sum(ie[:-1], len(ie)))
    )


def _is_valid_ro(ie: str) -> bool:
    return len(ie) == 14 and int(ie[13]) == (11 - _sum(ie[:13], 6, 9) % 11) % 10


def _is_valid_rr(ie: str) -> bool:
    return (
        len(ie) == 9
        and ie.startswith("24")
        and int(ie[8])
        == sum(int(d) * w for w, d in enumerate(ie[:8], start=1)) % 9
    )


def _is_valid_rs(ie: str) -> bool:
    return len(ie) == 10 and ie[9] == _dv(_sum(ie[:9], 2, 9))


def _is_valid_sp(ie: str) -> bool:
    def checksum(digits: str, weights: list[int]) -> str:
        total = sum(int(d) * w for d, w in zip(digits, weights))

        return str(total % 11 % 10)

    # Rural producer
    if re.fullmatch(r"P0[0-9]{11}", ie):
        return ie[9] == checksum(ie[1:9], SP_FIRST_WEIGHTS)

    return (
        re.fullmatch(r"[0-9]{12}", ie) is not None
        and ie[8] == checksum(ie[:8], SP_FIRST_WEIGHTS)
        and ie[11] == checksum(ie[:11], SP_SECOND_WEIGHTS)
    )


def _is_valid_to(ie: str) -> bool:
    # The former registration has a type (2 digits) after the prefix.
    if len(ie) == 11 and ie[2:4] in ("01", "02", "03", "99"):
        ie = ie[:2] + ie[4:]

    return _is_valid_default(ie)


VALIDATORS = {
    "AC": lambda ie: _is_valid_ac_df(ie, ("01",)),
    "AL": _is_valid_al,
    "AM": _is_valid_default,
    "AP": _is_valid_ap,
    "BA": _is_valid_ba,
    "CE": _is_valid_default,
    "DF": lambda ie: _is_valid_ac_df(ie, ("07", "08")),
    "ES": _is_valid_default,
    "GO": _is_valid_go,
    "MA": lambda ie: _is_valid_default(ie, ("12",)),
    "MG": _is_valid_mg,
    "MS": lambda ie: _is_valid_default(ie, ("28", "50")),
    "MT": _is_valid_mt,
    "PA": lambda ie: _is_valid_default(
        ie, ("15", "75", "76", "77", "78", "79")
    ),
    "PB": _is_valid_default,
    "PE": _is_valid_pe,
    "PI": _is_valid_default,
    "PR": _is_valid_pr,
    "RJ": _is_valid_rj,
    "RN": _is_valid_rn,
    "RO": _is_valid_ro,
    "RR": _is_valid_rr,
    "RS": _is_valid_rs,
    "SC": _is_valid_default,
    "SE": _is_valid_default,
    "SP": _is_valid_sp,
    "TO": _is_valid_to,
}
