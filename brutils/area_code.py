from functools import lru_cache

from brutils._internals import _load_data, _only_digits
from brutils.data.enums import UF
from brutils.ibge.uf import get_states
from brutils.schemas.area_code import AreaCodeInfo


def get_area_code_info(area_code: str | int) -> AreaCodeInfo | None:
    """
    Gets the state (and its region) that a Brazilian DDD (area code) belongs
    to.

    Args:
        area_code (str or int): The DDD.

    Returns:
        AreaCodeInfo or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_area_code_info("61")
        {'area_code': 61,
         'state_code': 'DF',
         'state_name': 'Distrito Federal',
         'region_code': 'CO',
         'region_name': 'Centro-Oeste',
         'state_codes': ['DF', 'GO']}
    """
    digits = _only_digits(area_code).lstrip("0")
    ufs = _load_data("area_codes").get(digits)

    if ufs is None:
        return None

    # The first state is the main one: DDD 61 is the DF and part of Goiás.
    state = next(state for state in get_states() if state["code"] == ufs[0])

    return {
        "area_code": int(digits),
        "state_code": state["code"],
        "state_name": state["name"],
        "region_code": state["region_code"],
        "region_name": state["region_name"],
        "state_codes": list(ufs),
    }


def get_area_codes_by_state(uf: str) -> list[int]:
    """
    Gets every DDD (area code) that serves a Brazilian state, under the Plano
    Geral de Numeração.

    Args:
        uf (str): The two-letter code of the state.

    Returns:
        list[int]: The list, empty if nothing is found.

    Example:
        >>> get_area_codes_by_state("SC")
        [42, 47, 48, 49]
    """
    if not isinstance(uf, str) or uf.strip().upper() not in UF.names:
        return []

    return [
        int(area_code)
        for area_code, ufs in _load_data("area_codes").items()
        if uf.strip().upper() in ufs
    ]


def get_area_code_by_municipality_code(code: str | int) -> int | None:
    """
    Gets the DDD (area code) in force for a Brazilian municipality, from its
    7-digit IBGE code.

    Args:
        code (str or int): The IBGE code of the municipality, with 7 digits.

    Returns:
        int or None: The DDD, or None if the municipality does not exist.

    Example:
        >>> get_area_code_by_municipality_code("3550308")
        11
    """
    return _load_area_codes_by_municipality().get(_only_digits(code))


@lru_cache(maxsize=1)
def _load_area_codes_by_municipality() -> dict[str, int]:
    """
    Load the area code of every municipality.

    Returns:
        dict[str, int]: The area codes by the IBGE code of the municipality.
    """
    return {
        municipality_code: area_code
        for municipality_code, _, area_code in _load_data("municipalities")
    }
