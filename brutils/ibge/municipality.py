import re
from functools import lru_cache

from brutils._internals import NOT_GIVEN, _load_data, _only_digits
from brutils.data.enums import UF_CODE
from brutils.schemas.municipality import Municipality
from brutils.text import remove_accents

# What is typed in place of the apostrophe of "d'Oeste"
APOSTROPHES_REGEX = re.compile("[’‘´`]")


def get_municipality_by_code(code: str | int) -> Municipality | None:
    """
    Gets a municipality from its IBGE code. It does not use the network.

    Args:
        code (str or int): The IBGE code, with 7 digits.

    Returns:
        Municipality or None: The municipality, None if the code is not found.

    Example:
        >>> get_municipality_by_code("3550308")
        {'code': '3550308', 'name': 'São Paulo', 'state_code': 'SP'}
        >>> get_municipality_by_code("1234567")
    """
    digits = _only_digits(code)
    name = _load_names_by_code().get(digits)

    return _build_municipality(digits, name) if name else None


def get_code_by_municipality_name(
    municipality_name: str | None = None, uf: str | None = None
) -> str | None:
    """
    Gets the IBGE code of a municipality. Accents, case and extra whitespace
    are ignored. It does not use the network.

    Args:
        municipality_name (str, optional): The name of the municipality.
        uf (str, optional): The code of the state. Without the name or the
            state, nothing is found.

    Returns:
        str or None: The IBGE code, None if the municipality is not found.

    Example:
        >>> get_code_by_municipality_name("Conceição do Coité", "BA")
        '2908408'
        >>> get_code_by_municipality_name("sao paulo", "sp")
        '3550308'
        >>> get_code_by_municipality_name("São Paulo", "RJ")
    """
    federal_unit = uf.strip().upper() if isinstance(uf, str) else ""

    return _load_codes_by_name().get(
        (federal_unit, _normalize_name(municipality_name))
    )


def get_municipalities(uf: str = NOT_GIVEN) -> list[Municipality]:
    """
    Returns Brazilian municipalities published by the IBGE, optionally filtered
    by state.

    The list is a copy inside the package: it does not access the network.

    Args:
        uf (str, optional): The two-letter code of the state. The
            municipalities of all the states are returned when it is not given,
            and None is invalid.

    Returns:
        list[Municipality]: The list, empty if nothing is found.

    Example:
        >>> get_municipalities("DF")
        [{'code': '5300108', 'name': 'Brasília', 'state_code': 'DF'}]
    """
    ibge_code = ""

    if uf is not NOT_GIVEN:
        federal_unit = uf.strip().upper() if isinstance(uf, str) else ""

        if federal_unit not in UF_CODE.__members__:
            return []

        ibge_code = UF_CODE[federal_unit].value

    return [
        _build_municipality(code, name)
        for code, name, _ in _load_data("municipalities")
        if code.startswith(ibge_code)
    ]


def get_municipalities_by_area_code(area_code: str | int) -> list[Municipality]:
    """
    Gets the Brazilian municipalities that dial a DDD (area code).

    Args:
        area_code (str or int): The DDD.

    Returns:
        list[Municipality]: The list, empty if nothing is found.

    Example:
        >>> get_municipalities_by_area_code("68")[0]
        {'code': '1200013', 'name': 'Acrelândia', 'state_code': 'AC'}
    """
    digits = _only_digits(area_code).lstrip("0")
    # The states of the DDD, the main one first
    ufs = _load_data("area_codes").get(digits)

    if ufs is None:
        return []

    municipalities = [
        _build_municipality(code, name)
        for code, name, municipality_area_code in _load_data("municipalities")
        if municipality_area_code == int(digits)
    ]

    return sorted(
        municipalities,
        key=lambda municipality: ufs.index(municipality["state_code"]),
    )


def _build_municipality(code: str, name: str) -> Municipality:
    """
    Build a municipality from an entry of the table.

    Args:
        code (str): The IBGE code, which starts with the code of the state.
        name (str): The name.

    Returns:
        Municipality: The municipality.
    """
    return {
        "code": code,
        "name": name,
        "state_code": UF_CODE(code[:2]).name,
    }


@lru_cache(maxsize=None)
def _load_names_by_code() -> dict[str, str]:
    """
    Index the names of the municipalities.

    Returns:
        dict[str, str]: The name of each IBGE code.
    """
    return {code: name for code, name, _ in _load_data("municipalities")}


@lru_cache(maxsize=None)
def _load_codes_by_name() -> dict[tuple[str, str], str]:
    """
    Index the IBGE codes of the municipalities.

    Returns:
        dict[tuple[str, str], str]: The code of each state and name.
    """
    return {
        (UF_CODE(code[:2]).name, _normalize_name(name)): code
        for code, name, _ in _load_data("municipalities")
    }


def _normalize_name(name: str) -> str:
    """
    Remove the differences that do not matter between two names.

    Args:
        name (str): The name of a municipality.

    Returns:
        str: The name in upper case, without accents or extra whitespace.
    """
    name = APOSTROPHES_REGEX.sub("'", remove_accents(name))

    return " ".join(name.split()).upper()
