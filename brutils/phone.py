import re
from random import choice, randint
from typing import Literal

from brutils._internals import (
    _apply_mask,
    _is_code,
    _load_data,
    _only_digits,
    _random_digits,
)

PHONE_CHARACTERS_REGEX = re.compile(r"[0-9\s()+./-]*")
COUNTRY_CODE_REGEX = re.compile(r"\s*(?:\+|00)\s*55")
SUBSCRIBER_LENGTH = 9
LANDLINE_LENGTH = 10
MOBILE_LENGTH = 11
SATELLITE_PREFIX = "700"

# Numbers without an area code: 0800 and similar, 4004 and 3003, and the
# public utility codes, such as 190
NON_GEOGRAPHIC_PREFIXES = ("0300", "0303", "0500", "0800", "0900")
ABBREVIATED_PREFIXES = ("300", "400")
UTILITY_CODES = (
    "100 102 103 104 105 106 111 112 115 116 117 118 121 123 125 127 128 "
    "129 130 132 133 134 135 136 138 141 142 145 146 147 148 150 151 152 "
    "153 154 155 156 157 158 159 160 161 162 163 164 165 166 167 168 174 "
    "180 181 185 188 190 191 192 193 194 195 196 197 198 199"
).split()

# The mask of a landline and the one of a mobile phone
PHONE_MASKS = {
    "sn": ("00000-0000", "00000-0000"),
    "nanp": ("(00) 0000-0000", "(00) 00000-0000"),
    "international": ("+00 00 0000-0000", "+00 00 00000-0000"),
    "e164": ("+000000000000", "+0000000000000"),
}
OBFUSCATED_PHONE_MASKS = {
    "sn": ("*****-**00", "*****-**00"),
    "nanp": ("(00) ****-**00", "(00) *****-**00"),
    "international": ("+00 00 ****-**00", "+00 00 *****-**00"),
    "e164": ("+0000******00", "+0000*******00"),
}

# FORMATTING
############


def format_phone(
    phone: str | int,
    mask: Literal[
        "sn", "nanp", "international", "e164", "service", "auto"
    ] = "sn",
    obfuscate: bool = False,
) -> str:
    """
    Formats a Brazilian phone number. An incomplete value is formatted as far
    as it goes, and it does not check if the number is valid.

    Args:
        phone (str or int): The phone number, with or without the country code.
        mask (str, optional): "sn" (default) for the number without the DDD,
            "nanp" for the DDD in parentheses, "international", "e164",
            "service" (0800, 4004, 190...) or "auto", which chooses one by the
            value.
        obfuscate (bool, optional): Whether to hide digits with "*". Defaults
            to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_phone("994029275")
        '99402-9275'
        >>> format_phone("11994029275", mask="nanp")
        '(11) 99402-9275'
        >>> format_phone("1635014415", mask="international")
        '+55 16 3501-4415'
        >>> format_phone("08001234567", mask="auto")
        '0800 123 4567'
        >>> format_phone("11994029275", mask="nanp", obfuscate=True)
        '(11) *****-**75'
    """
    masks = OBFUSCATED_PHONE_MASKS if obfuscate else PHONE_MASKS
    national = _normalize(phone)
    service = next(
        filter(_is_service, (national, _strip_country_code(phone))), None
    )

    if mask == "auto":
        digits = _only_digits(phone)

        if service:
            mask = "service"
        elif national != digits:
            mask = "international"
        else:
            mask = "nanp" if len(digits) > SUBSCRIBER_LENGTH else "sn"

    if mask == "service" or (service and mask in ("international", "e164")):
        return _format_service(service or _strip_country_code(phone), obfuscate)

    if mask in ("international", "e164"):
        landline_mask, mobile_mask = masks[mask]
        is_landline = len(national) <= LANDLINE_LENGTH

        return _apply_mask(
            f"55{national}" if national else "",
            landline_mask if is_landline else mobile_mask,
        )

    digits = _strip_country_code(phone)
    landline_mask, mobile_mask = masks["nanp" if mask == "nanp" else "sn"]

    return _apply_mask(
        digits, landline_mask if len(digits) == LANDLINE_LENGTH else mobile_mask
    )


def _format_service(digits: str, obfuscate: bool) -> str:
    """
    Format a service number.

    Args:
        digits (str): The digits of the number.
        obfuscate (bool): Whether to hide digits with "*".

    Returns:
        str: The formatted number. The public utility codes have no mask.
    """
    if digits.startswith(NON_GEOGRAPHIC_PREFIXES):
        return _apply_mask(
            digits, "0000 *** **00" if obfuscate else "0000 000 0000"
        )

    if digits.startswith(ABBREVIATED_PREFIXES):
        return _apply_mask(digits, "0000-**00" if obfuscate else "0000-0000")

    if obfuscate and not _is_service(digits):
        return "*" * len(digits)

    return digits


def parse(phone: str | int) -> str:
    """
    Removes the formatting characters of a phone number and returns only the
    digits, up to 11.

    The country code is removed too.

    Args:
        phone (str or int): The phone number.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("+55 (11) 98888-7777")
        '11988887777'
    """
    return _normalize(phone)[:MOBILE_LENGTH]


# OPERATIONS
############


def is_valid(
    phone_number: str | int,
    accept: Literal["mobile", "landline", "service"]
    | list[Literal["mobile", "landline", "service"]]
    | None = None,
    version: int = 1,
) -> bool:
    """
    Checks whether a phone number is valid. The country code and symbols are
    accepted, and the DDD must exist. It does not check if the number exists.

    Args:
        phone_number (str or int): The phone number.
        accept (str or list[str], optional): The type or types to accept:
            "mobile", "landline" and "service" (0800, 4004, 190...). Defaults to
            "mobile" and "landline".
        version (int, optional): 1 (default), or 2 to refuse the satellite
            numbers, which start with 700.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("(11) 99402-9275")
        True
        >>> is_valid("+55 11 99402-9275", accept="mobile")
        True
        >>> is_valid("1938814933", accept="mobile")
        False
        >>> is_valid("0800 123 4567", accept=["service"])
        True
    """
    if accept in ("mobile", "landline", "service"):
        accept = [accept]
    elif not isinstance(accept, (list, tuple, set)):
        accept = ["mobile", "landline"]

    if _is_code(phone_number):
        phone_number = str(phone_number)

    return (
        ("service" in accept and is_valid_service_phone(phone_number))
        or ("landline" in accept and is_valid_landline_phone(phone_number))
        or ("mobile" in accept and is_valid_mobile_phone(phone_number, version))
    )


def remove_symbols_phone(phone_number: str) -> str:
    """
    Removes common symbols from a Brazilian phone number string.

    Args:
        phone_number (str): The phone number to remove symbols.
                            Can include two digits DDD.

    Returns:
        str: A new string with the specified symbols removed.
    """

    cleaned_phone = (
        phone_number.replace("(", "")
        .replace(")", "")
        .replace("-", "")
        .replace("+", "")
        .replace(" ", "")
    )
    return cleaned_phone


def generate(
    type: Literal["mobile", "landline", "service"] | None = None,
) -> str:
    """
    Generate a valid and random phone number.

    Args:
        type (str): "landline", "mobile" or "service".
                    If not specified, generates a landline or a mobile one.

    Returns:
        str: A randomly generated valid phone number.

    Example:
        >>> generate()
        "2234451215"
        >>> generate("mobile")
        "1899115895"
        >>> generate("landline")
        "5535317900"
    """

    if type == "mobile":
        return _generate_mobile_phone()

    if type == "landline":
        return _generate_landline_phone()

    if type == "service":
        return _generate_service_phone()

    generate_functions = [_generate_landline_phone, _generate_mobile_phone]
    return choice(generate_functions)()


def remove_international_dialing_code(phone_number: str) -> str:
    """
    Function responsible for remove a international code phone

    Args:
        phone_number (str): The phone number with international code phone.

    Returns:
        str: The phone number without international code
            or the same phone number.

    Example:
    >>> remove_international_dialing_code("5511994029275")
    '11994029275'
    >>> remove_international_dialing_code("1635014415")
    '1635014415'
    >>> remove_international_dialing_code("+5511994029275")
    '+11994029275'
    """

    pattern = r"\+?55"

    if (
        re.search(pattern, phone_number)
        and len(phone_number.replace(" ", "")) > 11
    ):
        return phone_number.replace("55", "", 1)
    else:
        return phone_number


def is_valid_landline_phone(phone: str) -> bool:
    """
    Checks whether a phone number is a valid Brazilian landline number.

    Symbols and the country code are accepted, and the DDD must exist.

    Args:
        phone (str): The phone number.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid_landline_phone("(11) 3000-0000")
        True
        >>> is_valid_landline_phone("(20) 3000-0000")
        False
    """
    if not _has_only_phone_characters(phone):
        return False

    digits = _normalize(phone)

    return (
        len(digits) == LANDLINE_LENGTH
        and digits[:2] in _load_data("area_codes")
        and digits[2] in "23456"
    )


def is_valid_mobile_phone(phone: str, version: int = 1) -> bool:
    """
    Checks whether a phone number is a valid Brazilian mobile number.

    Symbols and the country code are accepted, and the DDD must exist.

    Args:
        phone (str): The phone number.
        version (int, optional): 1 (default), or 2 to refuse the satellite
            numbers, which start with 700.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid_mobile_phone("+55 11 98765-4321")
        True
        >>> is_valid_mobile_phone("(11) 3000-0000")
        False
    """
    if not _has_only_phone_characters(phone):
        return False

    digits = _normalize(phone)

    return (
        len(digits) == MOBILE_LENGTH
        and digits[:2] in _load_data("area_codes")
        and digits[2] in "789"
        and (
            not version
            or version == 1
            or not digits.startswith(SATELLITE_PREFIX, 2)
        )
    )


def is_valid_service_phone(phone: str) -> bool:
    """
    Checks whether a phone number is a valid Brazilian service number.

    Service numbers are 0800 and similar, 4004 and 3003, and public utility
    codes such as 190.

    Args:
        phone (str): The phone number.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid_service_phone("0800 123 4567")
        True
        >>> is_valid_service_phone("190")
        True
        >>> is_valid_service_phone("(11) 3000-0000")
        False
    """
    if not _has_only_phone_characters(phone):
        return False

    # "55" may be a country code or the start of a number without one.
    return _is_service(_normalize(phone)) or _is_service(
        _strip_country_code(phone)
    )


def _is_service(digits: str) -> bool:
    """
    Tell whether the digits are a service number.

    Args:
        digits (str): The digits, without the country code.

    Returns:
        bool: True if they are, False otherwise.
    """
    return (
        (len(digits) == 11 and digits.startswith(NON_GEOGRAPHIC_PREFIXES))
        or (len(digits) == 8 and digits.startswith(ABBREVIATED_PREFIXES))
        or digits in UTILITY_CODES
    )


def _has_only_phone_characters(phone: object) -> bool:
    return (
        isinstance(phone, str)
        and PHONE_CHARACTERS_REGEX.fullmatch(phone) is not None
    )


def _strip_country_code(phone: str | int) -> str:
    """
    Remove a country code written with "+55" or "0055".

    Args:
        phone (str or int): The phone number.

    Returns:
        str: The digits of the phone number.
    """
    return _only_digits(
        COUNTRY_CODE_REGEX.sub("", phone, count=1)
        if isinstance(phone, str) and COUNTRY_CODE_REGEX.match(phone)
        else phone
    )


def _normalize(phone: str | int) -> str:
    """
    Convert a phone number to its national digits.

    Args:
        phone (str or int): The phone number.

    Returns:
        str: The digits without the country code. A "55" with no "+" is a
            country code only if a complete number comes after it.
    """
    digits = _only_digits(phone)
    national = _strip_country_code(phone)

    if national != digits:
        return national

    for prefix in ("0055", "55"):
        if digits.startswith(prefix) and len(digits) - len(prefix) in (
            LANDLINE_LENGTH,
            MOBILE_LENGTH,
        ):
            return digits[len(prefix) :]

    return digits


def _generate_ddd_number() -> str:
    """
    Generate a valid DDD number.
    """
    return choice(list(_load_data("area_codes")))


def _generate_service_phone() -> str:
    """
    Generate a valid and random service phone number.
    """
    if choice([True, False]):
        return choice(NON_GEOGRAPHIC_PREFIXES) + _random_digits(7)

    return choice(ABBREVIATED_PREFIXES) + _random_digits(5)


def _generate_mobile_phone() -> str:
    """
    Generate a valid and random mobile phone number
    """
    ddd = _generate_ddd_number()
    client_number = [str(randint(0, 9)) for i in range(8)]

    phone_number = f"{ddd}9{''.join(client_number)}"

    return phone_number


def _generate_landline_phone() -> str:
    """
    Generate a valid and random landline phone number.
    """
    ddd = _generate_ddd_number()
    return f"{ddd}{randint(2, 5)}{str(randint(0, 9999999)).zfill(7)}"
