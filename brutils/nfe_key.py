import re

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _is_repeated,
    _mod11_remainder,
    _only_alphanumeric,
)
from brutils.data.enums import UF_CODE
from brutils.schemas.nfe_key import NfeKeyInfo

NFE_KEY_LENGTH = 44
# The XML files write the key after the name of the document.
XML_ID_PREFIX_REGEX = re.compile(r"^(?:nfe|cte|mdfe|bpe|nf3e|nfcom)", re.I)
NFE_KEY_FORMAT_REGEX = re.compile(
    rf"[0-9A-Za-z]{{4}}(?:{SEPARATORS}[0-9A-Za-z]{{4}})*"
)
# Only the root and the branch of the CNPJ may have letters.
NFE_KEY_REGEX = re.compile(r"[0-9]{6}[0-9A-Z]{12}[0-9]{26}")
CNPJ_START = 6
CNPJ_BASE_END = 18

# Emission types ("tpEmis") of each model of electronic document
EMISSION_TYPES_BY_MODEL = {
    "55": "12345679",  # NF-e
    "57": "134578",  # CT-e
    "58": "123",  # MDF-e
    "62": "12",  # NFCom
    "63": "12",  # BP-e
    "64": "1278",  # GTV-e
    "65": "12345679",  # NFC-e
    "66": "12",  # NF3e
    "67": "1578",  # CT-e OS
}
AUTHORIZATION_SITE_MODELS = ("62", "66")

# Random codes ("cNF") refused in the NF-e and in the NFC-e (NT 2019.001)
RANDOM_CODE_MODELS = ("55", "65")
DIGITS_SEQUENCE = "01234567890123456"

# FORMATTING
############


def format_nfe_key(nfe_key: str, pad: bool = False) -> str:
    """
    Formats a DF-e (Documento Fiscal eletrônico) access key (chave de acesso)
    into groups of 4 characters separated by spaces.

    Args:
        nfe_key (str): The access key.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_nfe_key("35170458716523000119550010000000121000123458")
        '3517 0458 7165 2300 0119 5500 1000 0000 1210 0012 3458'
    """
    return _apply_mask(_clean(nfe_key), " ".join(["0000"] * 11), pad)


def parse(nfe_key: str | int) -> str:
    """
    Removes the formatting characters of a DF-e (Documento Fiscal eletrônico)
    access key (chave de acesso) and returns the characters of the key.

    Args:
        nfe_key (str or int): The access key.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("NFe35170458716523000119550010000000121000123458")
        '35170458716523000119550010000000121000123458'
    """
    return _clean(nfe_key)[:NFE_KEY_LENGTH]


# OPERATIONS
############


def is_valid(nfe_key: str) -> bool:
    """
    Checks whether a DF-e (Documento Fiscal eletrônico) access key (chave de
    acesso) is valid.

    Accepts the keys of NF-e, NFC-e, CT-e, CT-e OS, MDF-e, BP-e, GTV-e, NF3e
    and NFCom.

    Args:
        nfe_key (str): The access key.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("35170458716523000119550010000000121000123458")
        True
        >>> is_valid("35170458716523000119550010000000121000123459")
        False
    """
    if not isinstance(nfe_key, str):
        return False

    body = _remove_xml_prefix(nfe_key)
    key = _only_alphanumeric(body)

    if not NFE_KEY_FORMAT_REGEX.fullmatch(body) or not NFE_KEY_REGEX.fullmatch(
        key
    ):
        return False

    month = int(key[4:6])
    model = key[20:22]
    number = key[25:34]

    if (
        key[:2] not in UF_CODE.values
        or not 1 <= month <= 12
        or model not in EMISSION_TYPES_BY_MODEL
        or int(number) == 0
        or key[34] not in EMISSION_TYPES_BY_MODEL[model]
    ):
        return False

    if model in RANDOM_CODE_MODELS and _is_refused_code(key[35:43], number):
        return False

    return key[43] == _checksum(key[:43])


def get_nfe_key_info(nfe_key: str) -> NfeKeyInfo | None:
    """
    Splits a DF-e (Documento Fiscal eletrônico) access key (chave de acesso)
    into its fields.

    Args:
        nfe_key (str): The access key.

    Returns:
        NfeKeyInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_nfe_key_info("35170458716523000119550010000000121000123458")
        {'state_code': 'SP',
         'year': 2017,
         'month': 4,
         'tax_id': '58716523000119',
         'model': '55',
         'series': 1,
         'number': 12,
         'emission_type': 1,
         'code': '00012345',
         'check_digit': 8}
    """
    if not is_valid(nfe_key):
        return None

    key = parse(nfe_key)
    model = key[20:22]
    info: NfeKeyInfo = {
        "state_code": UF_CODE(key[:2]).name,
        "year": 2000 + int(key[2:4]),
        "month": int(key[4:6]),
        "tax_id": key[6:20],
        "model": model,
        "series": int(key[22:25]),
        "number": int(key[25:34]),
        "emission_type": int(key[34]),
        "code": key[35:43],
        "check_digit": int(key[43]),
    }

    # In these models the site of the authorizer takes a digit of the code.
    if model in AUTHORIZATION_SITE_MODELS:
        info["authorization_site"] = int(key[35])
        info["code"] = key[36:43]

    return info


def _remove_xml_prefix(nfe_key: str | int) -> str:
    """
    Remove the prefix an access key has in the Id attribute of the XML.

    Args:
        nfe_key (str or int): The access key.

    Returns:
        str: The access key without the prefix.
    """
    return XML_ID_PREFIX_REGEX.sub("", str(nfe_key).strip(), count=1).strip()


def _clean(nfe_key: str | int) -> str:
    """
    Keep only the characters that may be part of an access key.

    Args:
        nfe_key (str or int): The access key.

    Returns:
        str: The digits, and the letters in the positions of the CNPJ.
    """
    if not _is_code(nfe_key):
        return ""

    key = ""

    for char in _only_alphanumeric(_remove_xml_prefix(nfe_key)):
        if char.isdigit() or CNPJ_START <= len(key) < CNPJ_BASE_END:
            key += char

    return key


def _is_refused_code(code: str, number: str) -> bool:
    """
    Tell whether the random code of an NF-e or NFC-e is refused.

    Args:
        code (str): The 8 digits of the random code.
        number (str): The 9 digits of the number of the document.

    Returns:
        bool: True for a repeated digit, a sequence or the document number.
    """
    return (
        _is_repeated(code)
        or code in DIGITS_SEQUENCE
        or int(code) == int(number)
    )


def _checksum(base: str) -> str:
    """
    Calculate the check digit of an access key.

    Args:
        base (str): The access key without its check digit.

    Returns:
        str: The check digit.
    """
    remainder = _mod11_remainder(base)

    return {0: "0", 1: "0", 10: "1"}.get(remainder, str(11 - remainder))
