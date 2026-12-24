import re

from brutils import cnpj, cpf
from brutils._internals import (
    SEPARATORS,
    _is_repeated,
    _mod11_remainder,
    _only_alphanumeric,
)
from brutils.data.enums import UF_CODE
from brutils.schemas.nfse_key import NfseKeyInfo

NFSE_KEY_LENGTH = 50
# Municipality, environment, tax id type, tax id, number, date, code and digit
NFSE_KEY_REGEX = re.compile(
    r"(?:NFS)?"
    + SEPARATORS.join(
        [
            "[0-9]{7}",
            "[12]",
            "[12]",
            "[0-9A-Z]{14}",
            "[0-9]{13}",
            "[0-9]{4}",
            "[0-9]{9}",
            "[0-9]",
        ]
    ),
    re.I | re.A,
)
CPF_TYPE = "1"
CPF_PADDING = "000"

# FORMATTING
############


def parse(nfse_key: str | int) -> str:
    """
    Removes the formatting characters of a national NFS-e access key (chave de
    acesso).

    Args:
        nfse_key (str or int): The access key.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse(
        ...     "NFS35503082258716523000119000000000001226011357924683",
        ... )
        '35503082258716523000119000000000001226011357924683'
    """
    # The XML files write the key after "NFS".
    return re.sub(r"^[A-Z]+", "", _only_alphanumeric(nfse_key))[
        :NFSE_KEY_LENGTH
    ]


# OPERATIONS
############


def is_valid(nfse_key: str) -> bool:
    """
    Checks whether a national NFS-e access key (chave de acesso) is valid.

    Args:
        nfse_key (str): The access key.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid(
        ...     "35503082258716523000119000000000001226011357924683",
        ... )
        True
        >>> is_valid(
        ...     "35503082258716523000119000000000001226011357924684",
        ... )
        False
    """
    if not isinstance(nfse_key, str) or not NFSE_KEY_REGEX.fullmatch(
        nfse_key.strip()
    ):
        return False

    key = parse(nfse_key)

    return (
        key[:2] in UF_CODE.values
        and _is_valid_tax_id(key[8], key[9:23])
        and int(key[23:36]) != 0
        and 1 <= int(key[38:40]) <= 12
        and key[49] == _checksum(key[:49])
    )


def get_nfse_key_info(nfse_key: str) -> NfseKeyInfo | None:
    """
    Splits a national NFS-e access key (chave de acesso) into its fields.

    Args:
        nfse_key (str): The access key.

    Returns:
        NfseKeyInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_nfse_key_info(
        ...     "35503082258716523000119000000000001226011357924683",
        ... )
        {'municipality_code': '3550308',
         'state_code': 'SP',
         'generator_environment': 2,
         'tax_id_type': 'cnpj',
         'tax_id': '58716523000119',
         'number': 12,
         'year': 2026,
         'month': 1,
         'code': '135792468',
         'check_digit': 3}
    """
    if not is_valid(nfse_key):
        return None

    key = parse(nfse_key)
    is_cpf = key[8] == CPF_TYPE

    return {
        "municipality_code": key[:7],
        "state_code": UF_CODE(key[:2]).name,
        "generator_environment": int(key[7]),
        "tax_id_type": "cpf" if is_cpf else "cnpj",
        "tax_id": key[12:23] if is_cpf else key[9:23],
        "number": int(key[23:36]),
        "year": 2000 + int(key[36:38]),
        "month": int(key[38:40]),
        "code": key[40:49],
        "check_digit": int(key[49]),
    }


def _is_valid_tax_id(type_digit: str, tax_id: str) -> bool:
    """
    Validate the CPF or the CNPJ of the issuer.

    Args:
        type_digit (str): "1" for CPF or "2" for CNPJ.
        tax_id (str): The 14 characters of the tax id. A CPF has 3 zeros
            before it.

    Returns:
        bool: True if the tax id is valid.
    """
    if type_digit == CPF_TYPE:
        return tax_id.startswith(CPF_PADDING) and cpf.is_valid(tax_id[3:])

    return not _is_repeated(tax_id) and cnpj.is_valid(tax_id, version=2)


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
