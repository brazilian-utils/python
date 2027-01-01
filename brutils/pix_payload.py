import re
import unicodedata
from decimal import ROUND_HALF_UP, Decimal

from brutils._internals import _is_finite
from brutils.pix_key import get_pix_key_info
from brutils.schemas.pix_payload import PixPayloadInfo

# The payload ("copia e cola") is the BR Code of the Banco Central: a list of
# fields with id (2 digits), length (2 digits) and value.
# Manual do BR Code: https://www.bcb.gov.br/content/estabilidadefinanceira/spb_docs/ManualBRCode.pdf
PIX_GUI = "br.gov.bcb.pix"

# Fields of the payload
FORMAT_ID = "00"
POINT_OF_INITIATION_ID = "01"
MERCHANT_ACCOUNT_ID = "26"
CATEGORY_CODE_ID = "52"
CURRENCY_ID = "53"
AMOUNT_ID = "54"
COUNTRY_ID = "58"
MERCHANT_NAME_ID = "59"
MERCHANT_CITY_ID = "60"
ADDITIONAL_DATA_ID = "62"
CRC_TAG = "6304"

# Fields of the merchant account
GUI_ID = "00"
KEY_ID = "01"
DESCRIPTION_ID = "02"
WITHDRAWAL_FACILITATOR_ID = "03"
URL_ID = "25"

# Field of the additional data
TXID_ID = "05"
ABSENT_TXID = "***"

BRL_CODE = "986"
STATIC = "11"
DYNAMIC = "12"

FIELD_MAX_LENGTH = 99
DESCRIPTION_MAX_LENGTH = 72
MERCHANT_NAME_MAX_LENGTH = 25
MERCHANT_CITY_MAX_LENGTH = 15
AMOUNT_MAX_LENGTH = 13
URL_MAX_LENGTH = 77

TXID_REGEX = re.compile(r"[A-Za-z0-9]{1,25}")
AMOUNT_REGEX = re.compile(r"[0-9]+(?:\.[0-9]{0,2})?")
_HOST_LABEL = r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?"
URL_REGEX = re.compile(
    rf"{_HOST_LABEL}(?:\.{_HOST_LABEL})+"
    r"(?:/(?:%[0-9a-f]{2}|[a-z0-9._~!$&'()*+,;=:@-])*)*",
    re.I | re.A,
)


def generate(
    merchant_name: str | None = None,
    merchant_city: str | None = None,
    key: str | None = None,
    url: str | None = None,
    amount: float | Decimal | None = None,
    txid: str | None = None,
    description: str | None = None,
) -> str | None:
    """
    Generates the payload of a Pix BR Code, the string behind a Pix QR Code and
    behind "Pix copia e cola".

    Args:
        merchant_name (str, optional): The name of the receiver, cut at 25
            characters.
        merchant_city (str, optional): The city of the receiver, cut at 15
            characters.
        key (str, optional): The Pix key, for a static payload.
        url (str, optional): The URL of the charge, without "https://", for a
            dynamic payload. Give either this or the key.
        amount (float or Decimal, optional): The amount in reais. The payer
            chooses it if absent. Only with a key.
        txid (str, optional): The identifier of the charge, with up to 25
            letters and digits. Only with a key.
        description (str, optional): A message to the payer.

    Returns:
        str or None: The payload ("copia e cola"), or None if a parameter is
            invalid.

    Example:
        >>> generate(
        ...     "Fulano de Tal",
        ...     "BRASILIA",
        ...     key="123e4567-e12b-12d1-a456-426655440000",
        ... )
        ('00020126580014br.gov.bcb.pix0136123e4567-e12b-12d1-a456-4266554400005204000053039865802BR5913Fulano '
         'de Tal6008BRASILIA62070503***63041D3D')
    """
    name = _to_ascii(merchant_name, MERCHANT_NAME_MAX_LENGTH)
    city = _to_ascii(merchant_city, MERCHANT_CITY_MAX_LENGTH)

    # Exactly one of key (static) and url (dynamic) must be given.
    if not name or not city or (key is None) == (url is None):
        return None

    account = _build_field(GUI_ID, PIX_GUI)

    if url is not None:
        if (
            amount is not None
            or txid is not None
            or not isinstance(url, str)
            or len(url) > URL_MAX_LENGTH
            or not URL_REGEX.fullmatch(url)
        ):
            return None

        account += _build_field(URL_ID, url)
    else:
        key_info = get_pix_key_info(key)

        if key_info is None:
            return None

        account += _build_field(KEY_ID, key_info["value"])

    formatted_amount = _format_amount(amount)

    if (amount is not None and formatted_amount is None) or (
        txid is not None
        and (not isinstance(txid, str) or not TXID_REGEX.fullmatch(txid))
    ):
        return None

    # The description takes the room left in the field, 4 being its header.
    room = min(DESCRIPTION_MAX_LENGTH, FIELD_MAX_LENGTH - len(account) - 4)
    clean_description = _to_ascii(description, max(room, 0))

    if clean_description:
        account += _build_field(DESCRIPTION_ID, clean_description)

    payload = _build_field(FORMAT_ID, "01")

    if url is not None:
        payload += _build_field(POINT_OF_INITIATION_ID, DYNAMIC)

    payload += _build_field(MERCHANT_ACCOUNT_ID, account)
    payload += _build_field(CATEGORY_CODE_ID, "0000")
    payload += _build_field(CURRENCY_ID, BRL_CODE)

    if formatted_amount is not None:
        payload += _build_field(AMOUNT_ID, formatted_amount)

    payload += _build_field(COUNTRY_ID, "BR")
    payload += _build_field(MERCHANT_NAME_ID, name)
    payload += _build_field(MERCHANT_CITY_ID, city)
    payload += _build_field(
        ADDITIONAL_DATA_ID, _build_field(TXID_ID, txid or ABSENT_TXID)
    )
    payload += CRC_TAG

    return payload + _checksum(payload)


def is_valid(pix_payload: str) -> bool:
    """
    Validates a Pix BR Code payload, the string behind a Pix QR Code and behind
    "Pix copia e cola".

    Args:
        pix_payload (str): The payload.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid(
        ...     "00020126580014br.gov.bcb.pix0136123e4567-e12b-12d1-a456-4266554400005204000053039865802BR5913Fulano de Tal6008BRASILIA62070503***63041D3D",
        ... )
        True
    """
    if not isinstance(pix_payload, str):
        return False

    payload = pix_payload.strip()

    if (
        payload[-8:-4] != CRC_TAG
        or _checksum(payload[:-4]) != payload[-4:].upper()
        or not payload.startswith(_build_field(FORMAT_ID, "01"))
    ):
        return False

    # The CRC has to be the last field, after the end of all the others.
    fields = _read_fields(payload[:-8])

    if fields is None or CRC_TAG[:2] in fields:
        return False

    account = _find_merchant_account(fields)
    txid = (_read_fields(fields.get(ADDITIONAL_DATA_ID, "")) or {}).get(TXID_ID)

    return (
        fields.get(POINT_OF_INITIATION_ID, STATIC) in (STATIC, DYNAMIC)
        and re.fullmatch(r"[0-9]{4}", fields.get(CATEGORY_CODE_ID, ""))
        is not None
        and fields.get(CURRENCY_ID) == BRL_CODE
        and fields.get(COUNTRY_ID) == "BR"
        and 0
        < len(fields.get(MERCHANT_NAME_ID, ""))
        <= MERCHANT_NAME_MAX_LENGTH
        and 0
        < len(fields.get(MERCHANT_CITY_ID, ""))
        <= MERCHANT_CITY_MAX_LENGTH
        and account is not None
        and _is_valid_merchant_account(account)
        and _is_valid_amount(fields.get(AMOUNT_ID), account)
        and txid is not None
        and (
            URL_ID in account
            or txid == ABSENT_TXID
            or TXID_REGEX.fullmatch(txid) is not None
        )
    )


def get_pix_payload_info(pix_payload: str) -> PixPayloadInfo | None:
    """
    Splits a Pix BR Code payload, the string behind a Pix QR Code and behind
    "Pix copia e cola", into its fields.

    Args:
        pix_payload (str): The payload.

    Returns:
        PixPayloadInfo or None: The data, or None if the value is invalid or
            not found.

    Example:
        >>> get_pix_payload_info(
        ...     "00020126580014br.gov.bcb.pix0136123e4567-e12b-12d1-a456-4266554400005204000053039865802BR5913Fulano de Tal6008BRASILIA62070503***63041D3D",
        ... )
        {'merchant_name': 'Fulano de Tal',
         'merchant_city': 'BRASILIA',
         'point_of_initiation': 'static',
         'key': '123e4567-e12b-12d1-a456-426655440000'}
    """
    if not is_valid(pix_payload):
        return None

    fields = _read_fields(pix_payload.strip()) or {}
    account = _find_merchant_account(fields) or {}
    is_url = URL_ID in account
    is_dynamic = is_url or fields.get(POINT_OF_INITIATION_ID) == DYNAMIC

    info: PixPayloadInfo = {
        "merchant_name": fields[MERCHANT_NAME_ID],
        "merchant_city": fields[MERCHANT_CITY_ID],
        "point_of_initiation": "dynamic" if is_dynamic else "static",
    }

    if KEY_ID in account:
        info["key"] = account[KEY_ID]

    if is_url:
        info["url"] = account[URL_ID]

    if DESCRIPTION_ID in account:
        info["description"] = account[DESCRIPTION_ID]

    if WITHDRAWAL_FACILITATOR_ID in account:
        info["withdrawal_facilitator"] = account[WITHDRAWAL_FACILITATOR_ID]

    # With a URL, the amount and the txid come from the bank, not from here.
    if not is_url:
        txid = (_read_fields(fields[ADDITIONAL_DATA_ID]) or {})[TXID_ID]

        if AMOUNT_ID in fields:
            info["amount"] = float(fields[AMOUNT_ID])

        if txid != ABSENT_TXID:
            info["txid"] = txid

    return info


def _build_field(field_id: str, value: str) -> str:
    return f"{field_id}{len(value):02d}{value}"


def _read_fields(payload: str) -> dict[str, str] | None:
    """
    Read a list of fields with id, length and value.

    Args:
        payload (str): The text to be read.

    Returns:
        dict[str, str] or None: The values by id, or None if the text is
            malformed or repeats an id.
    """
    fields: dict[str, str] = {}
    position = 0

    while position < len(payload):
        header = payload[position : position + 4]

        if not re.fullmatch(r"[0-9]{4}", header):
            return None

        field_id, length = header[:2], int(header[2:])
        value = payload[position + 4 : position + 4 + length]

        if length == 0 or len(value) < length or field_id in fields:
            return None

        fields[field_id] = value
        position += 4 + length

    return fields


def _find_merchant_account(fields: dict[str, str]) -> dict[str, str] | None:
    """
    Find the Pix among the merchant accounts (fields 26 to 51).

    Args:
        fields (dict[str, str]): The fields of the payload.

    Returns:
        dict[str, str] or None: The fields of the account, or None.
    """
    for field_id in range(26, 52):
        account = _read_fields(fields.get(str(field_id), "")) or {}

        if account.get(GUI_ID, "").lower() == PIX_GUI:
            return account

    return None


def _is_valid_merchant_account(account: dict[str, str]) -> bool:
    """
    Validate the key or the URL of a merchant account.

    Args:
        account (dict[str, str]): The fields of the account.

    Returns:
        bool: True for a URL, or for a key as the DICT writes it.
    """
    facilitator = account.get(WITHDRAWAL_FACILITATOR_ID)

    if URL_ID in account:
        return (
            KEY_ID not in account
            and facilitator is None
            and URL_REGEX.fullmatch(account[URL_ID]) is not None
        )

    key_info = get_pix_key_info(account.get(KEY_ID, ""))

    return (
        key_info is not None
        and key_info["value"] == account[KEY_ID]
        and (
            facilitator is None
            or re.fullmatch(r"[0-9]{8}", facilitator) is not None
        )
    )


def _is_valid_amount(amount: str | None, account: dict[str, str]) -> bool:
    """
    Validate the amount of a payload.

    Args:
        amount (str or None): The amount, None if absent.
        account (dict[str, str]): The fields of the merchant account.

    Returns:
        bool: True if valid. Zero is only for dynamic and withdrawal codes.
    """
    if amount is None:
        return True

    return (
        AMOUNT_REGEX.fullmatch(amount) is not None
        and len(amount) <= AMOUNT_MAX_LENGTH
        and (
            float(amount) > 0
            or URL_ID in account
            or WITHDRAWAL_FACILITATOR_ID in account
        )
    )


def _format_amount(amount: object) -> str | None:
    """
    Write an amount with two decimal places.

    Args:
        amount (object): The amount in reais.

    Returns:
        str or None: The amount, or None if it is absent, not positive, too
            large or has fractions of a cent.
    """
    if (
        not isinstance(amount, (int, float, Decimal))
        or isinstance(amount, bool)
        or not _is_finite(amount)
        or amount <= 0
        or amount >= 10**AMOUNT_MAX_LENGTH
    ):
        return None

    # 0.1 + 0.2 is still 0.30: ten decimal places hide the binary error.
    exact = Decimal(amount).quantize(Decimal("1e-10"), ROUND_HALF_UP)
    formatted = f"{exact:.2f}"

    if Decimal(formatted) != exact or len(formatted) > AMOUNT_MAX_LENGTH:
        return None

    return formatted if exact else None


def _to_ascii(text: object, max_length: int) -> str:
    """
    Remove the accents and the characters a payload does not take.

    Args:
        text (object): The text.
        max_length (int): The length the text is cut at.

    Returns:
        str: The clean text, "" if the value is not a string.
    """
    if not isinstance(text, str):
        return ""

    clean = re.sub(r"\s", " ", unicodedata.normalize("NFD", text))
    clean = re.sub(r"[^ -~]", "", clean)

    return re.sub(r" {2,}", " ", clean).strip()[:max_length].strip()


def _checksum(payload: str) -> str:
    """
    Calculate the CRC-16/CCITT-FALSE of a payload.

    Args:
        payload (str): The payload up to "6304".

    Returns:
        str: The 4 hexadecimal digits.
    """
    crc = 0xFFFF

    for byte in payload.encode("utf-8", "surrogatepass"):
        crc ^= byte << 8

        for _ in range(8):
            crc = (crc << 1 ^ (0x1021 if crc & 0x8000 else 0)) & 0xFFFF

    return f"{crc:04X}"
