import re
from typing import Literal

from brutils._internals import _only_alphanumeric
from brutils.data.enums import UF

ALLOWED_CHARACTERS_REGEX = re.compile(r"[0-9A-Za-z\s.\-/]+")
CRP_LAST_REGION = 24

_NUMBER_AND_UF_REGEX = re.compile(r"[0-9]{4,6}(?P<uf>[A-Z]{2})")

REGEX_BY_COUNCIL = {
    "OAB": _NUMBER_AND_UF_REGEX,
    "CRM": _NUMBER_AND_UF_REGEX,
    "CRO": re.compile(
        r"[0-9]{3,6}(?P<uf>[A-Z]{2})"
        r"|CRO(?P<council_uf>[A-Z]{2})(?P<category>[A-Z]{1,3})?"
        r"[0-9]{3,6}(?P<suffix>IS|R)?"
    ),
    "CRP": re.compile(r"(?P<region>[0-9]{2})[0-9]{4,6}"),
    "CRC": re.compile(
        r"(?P<uf>[A-Z]{2})[0-9]{6}[OP][0-9](?:[TS](?P<transfer_uf>[A-Z]{2}))?"
    ),
}

# Suffixes each category of the CRO takes ("" is the dentist, no category).
CRO_SUFFIXES_BY_CATEGORY = {
    "": ["IS", "R"],
    "TPD": ["IS", "R"],
    "TSB": ["IS"],
    "ASB": ["IS"],
    "APD": ["IS"],
    "CLM": [],
    "CLF": [],
    "LPM": [],
    "LPF": [],
    "PV": [],
    "T": [],
}


def is_valid(
    registration: str | None = None,
    council: Literal["OAB", "CRM", "CRO", "CRP", "CRC"] | None = None,
    uf: str | None = None,
) -> bool:
    """
    Checks the structure of a professional council registration number
    (registro/inscrição profissional).

    Only the format is checked: these councils do not publish a check digit.

    Args:
        registration (str, optional): The registration number.
        council (str, optional): The council: "OAB", "CRM", "CRO", "CRP" or
            "CRC".
        uf (str, optional): The state the registration must be from. Any state
            by default.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("123456/SP", "OAB")
        True
        >>> is_valid("123456/SP", "OAB", uf="RJ")
        False
    """
    if (
        not isinstance(registration, str)
        or not ALLOWED_CHARACTERS_REGEX.fullmatch(registration)
        or not isinstance(council, str)
        or council not in REGEX_BY_COUNCIL
    ):
        return False

    match = REGEX_BY_COUNCIL[council].fullmatch(
        _only_alphanumeric(registration)
    )

    if match is None:
        return False

    groups = match.groupdict()
    region = groups.get("region")

    if region is not None:
        return 1 <= int(region) <= CRP_LAST_REGION

    council_uf = groups.get("council_uf")

    if council_uf is not None and not _is_known_cro_category(
        groups["category"] or "", groups["suffix"]
    ):
        return False

    transfer_uf = groups.get("transfer_uf")

    if transfer_uf is not None and transfer_uf not in UF.names:
        return False

    registration_uf = groups.get("uf") or council_uf

    if registration_uf not in UF.names:
        return False

    return not uf or registration_uf == str(uf).strip().upper()


def _is_known_cro_category(category: str, suffix: str | None) -> bool:
    """
    Check the category and the suffix of a CRO registration.

    Args:
        category (str): The letters of the category, "" for a dentist.
        suffix (str or None): "IS", "R" or None.

    Returns:
        bool: True if the category exists and takes the suffix.
    """
    if category not in CRO_SUFFIXES_BY_CATEGORY:
        return False

    return suffix is None or suffix in CRO_SUFFIXES_BY_CATEGORY[category]
