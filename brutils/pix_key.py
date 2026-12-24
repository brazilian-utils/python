import re
from typing import Literal

from brutils import cnpj, cpf, phone
from brutils._internals import SEPARATORS, _is_repeated, _only_alphanumeric
from brutils.schemas.pix_key import PixKeyInfo

EMAIL_MAX_LENGTH = 77

# DICT API of the Banco Central: https://www.bcb.gov.br/content/estabilidadefinanceira/pix/API-DICT.html
EVP_REGEX = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}"
)
EMAIL_REGEX = re.compile(
    r"[a-z0-9.!#$'*+/=?^_`{|}~-]+"
    r"@[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
    r"(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)*"
)
CPF_REGEX = re.compile(SEPARATORS.join(["[0-9]{3}"] * 3 + ["[0-9]{2}"]))
CNPJ_REGEX = re.compile(
    SEPARATORS.join(
        ["[0-9A-Z]{2}", "[0-9A-Z]{3}", "[0-9A-Z]{3}", "[0-9A-Z]{4}", "[0-9]{2}"]
    ),
    re.I | re.A,
)
PHONE_REGEX = re.compile(r"[0-9 ()+.-]+")


def is_valid(
    pix_key: str,
    accept: list[Literal["cpf", "cnpj", "email", "phone", "evp"]] | None = None,
) -> bool:
    """
    Validates a Pix key against the DICT key formats.

    Args:
        pix_key (str): The Pix key.
        accept (list[str], optional): The types of key to accept: "cpf",
            "cnpj", "email", "phone" and "evp" (random key). Accepts all by
            default.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("123.456.789-09")
        True
        >>> is_valid("123.456.789-09", accept=["email"])
        False
    """
    info = get_pix_key_info(pix_key)

    return info is not None and (
        not isinstance(accept, list) or info["type"] in accept
    )


def get_pix_key_info(pix_key: str) -> PixKeyInfo | None:
    """
    Identifies the type of a Pix key and returns the key in canonical form.

    Args:
        pix_key (str): The Pix key.

    Returns:
        PixKeyInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_pix_key_info("(11) 98765-4321")
        {'type': 'phone', 'value': '+5511987654321'}
    """
    if not isinstance(pix_key, str):
        return None

    key = pix_key.strip()
    lower_key = key.lower()
    compact_key = _only_alphanumeric(key)

    if EVP_REGEX.fullmatch(lower_key):
        return {"type": "evp", "value": lower_key}

    if "@" in key:
        if EMAIL_REGEX.fullmatch(lower_key) and len(key) <= EMAIL_MAX_LENGTH:
            return {"type": "email", "value": lower_key}

        return None

    if (
        CNPJ_REGEX.fullmatch(key)
        and not _is_repeated(compact_key)
        and cnpj.is_valid(compact_key, version=2)
    ):
        return {"type": "cnpj", "value": compact_key}

    # Checked before the phone: a number may be both.
    if CPF_REGEX.fullmatch(key) and cpf.is_valid(compact_key):
        return {"type": "cpf", "value": compact_key}

    if PHONE_REGEX.fullmatch(key) and phone.is_valid_mobile_phone(key):
        return {"type": "phone", "value": f"+55{phone.parse(key)}"}

    return None
