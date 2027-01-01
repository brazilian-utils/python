import re
from random import choice, randint

from brutils._internals import _load_data, _only_digits

PHONE_CHARACTERS_REGEX = re.compile(r"[0-9\s()+./-]*")
COUNTRY_CODE_REGEX = re.compile(r"\s*(?:\+|00)\s*55")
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


# FORMATTING
############
def format_phone(phone: str) -> str | None:
    """
    Function responsible for formatting a telephone number

    Args:
        phone_number (str): The phone number to format.

    Returns:
        str: The formatted phone number, or None if the number is not valid.


    >>> format_phone("11994029275")
    '(11)99402-9275'
    >>> format_phone("1635014415")
    '(16)3501-4415'
    >>> format_phone("333333")
    """
    if not is_valid(phone):
        return None

    ddd = phone[:2]
    phone_number = phone[2:]

    return f"({ddd}){phone_number[:-4]}-{phone_number[-4:]}"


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


def is_valid(phone_number: str, type: str = None) -> bool:
    """
    Returns if a Brazilian phone number is valid.
    It does not verify if the number actually exists.

    Args:
        phone_number (str): The phone number to validate.
                            Only digits, without country code.
                            It should include two digits DDD.
        type (str): "mobile" or "landline".
                    If not specified, checks for one or another.

    Returns:
        bool: True if the phone number is valid. False otherwise.
    """

    if type == "landline":
        return _is_valid_landline(phone_number)
    if type == "mobile":
        return _is_valid_mobile(phone_number)

    return _is_valid_landline(phone_number) or _is_valid_mobile(phone_number)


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


def generate(type: str = None) -> str:
    """
    Generate a valid and random phone number.

    Args:
        type (str): "landline" or "mobile".
                    If not specified, checks for one or another.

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

    Unlike is_valid_phone, it accepts formatted numbers and the country code,
    and checks if the DDD exists.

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

    Unlike is_valid_phone, it accepts formatted numbers and the country code,
    and checks if the DDD exists.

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
    return any(
        (len(digits) == 11 and digits.startswith(NON_GEOGRAPHIC_PREFIXES))
        or (len(digits) == 8 and digits.startswith(ABBREVIATED_PREFIXES))
        or digits in UTILITY_CODES
        for digits in (_normalize(phone), _strip_country_code(phone))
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


def _is_valid_mobile(phone_number: str) -> bool:
    """
    Returns if a Brazilian mobile number is valid.
    It does not verify if the number actually exists.

    Args:
        phone_number (str): The mobile number to validate.
                            Only digits, without country code.
                            It should include two digits DDD.

    Returns:
        bool: True if the phone number is valid. False otherwise.
    """

    pattern = re.compile(r"^[1-9][1-9][9]\d{8}$")
    return (
        isinstance(phone_number, str)
        and re.match(pattern, phone_number) is not None
    )


def _is_valid_landline(phone_number: str) -> bool:
    """
    Returns if a Brazilian landline number is valid.
    It does not verify if the number actually exists.

    Args:
        phone_number (str): The landline number to validate.
                            Only digits, without country code.
                            It should include two digits DDD.

    Returns:
        bool: True if the phone number is valid. False otherwise.
    """

    pattern = re.compile(r"^[1-9][1-9][2-5]\d{7}$")
    return (
        isinstance(phone_number, str)
        and re.match(pattern, phone_number) is not None
    )


def _generate_ddd_number() -> str:
    """
    Generate a valid DDD number.
    """
    return f"{''.join([str(randint(1, 9)) for i in range(2)])}"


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
