import re
import unicodedata

from brutils._internals import SEPARATORS, _is_code, _only_digits
from brutils.data.enums.uf import UF, UF_CODE
from brutils.schemas.municipality import Municipality
from brutils.schemas.state import Region, State

STATE_CAPITALS = {
    "AC": ("Rio Branco", "1200401"),
    "AL": ("Maceió", "2704302"),
    "AM": ("Manaus", "1302603"),
    "AP": ("Macapá", "1600303"),
    "BA": ("Salvador", "2927408"),
    "CE": ("Fortaleza", "2304400"),
    "DF": ("Brasília", "5300108"),
    "ES": ("Vitória", "3205309"),
    "GO": ("Goiânia", "5208707"),
    "MA": ("São Luís", "2111300"),
    "MG": ("Belo Horizonte", "3106200"),
    "MS": ("Campo Grande", "5002704"),
    "MT": ("Cuiabá", "5103403"),
    "PA": ("Belém", "1501402"),
    "PB": ("João Pessoa", "2507507"),
    "PE": ("Recife", "2611606"),
    "PI": ("Teresina", "2211001"),
    "PR": ("Curitiba", "4106902"),
    "RJ": ("Rio de Janeiro", "3304557"),
    "RN": ("Natal", "2408102"),
    "RO": ("Porto Velho", "1100205"),
    "RR": ("Boa Vista", "1400100"),
    "RS": ("Porto Alegre", "4314902"),
    "SC": ("Florianópolis", "4205407"),
    "SE": ("Aracaju", "2800308"),
    "SP": ("São Paulo", "3550308"),
    "TO": ("Palmas", "1721000"),
}

# The time zone of the capital (IANA)
STATE_TIMEZONES = {
    "AC": "America/Rio_Branco",
    "AL": "America/Maceio",
    "AM": "America/Manaus",
    "AP": "America/Belem",
    "BA": "America/Bahia",
    "CE": "America/Fortaleza",
    "DF": "America/Sao_Paulo",
    "ES": "America/Sao_Paulo",
    "GO": "America/Sao_Paulo",
    "MA": "America/Fortaleza",
    "MG": "America/Sao_Paulo",
    "MS": "America/Campo_Grande",
    "MT": "America/Cuiaba",
    "PA": "America/Belem",
    "PB": "America/Fortaleza",
    "PE": "America/Recife",
    "PI": "America/Fortaleza",
    "PR": "America/Sao_Paulo",
    "RJ": "America/Sao_Paulo",
    "RN": "America/Fortaleza",
    "RO": "America/Porto_Velho",
    "RR": "America/Boa_Vista",
    "RS": "America/Sao_Paulo",
    "SC": "America/Sao_Paulo",
    "SE": "America/Maceio",
    "SP": "America/Sao_Paulo",
    "TO": "America/Araguaina",
}

# CEP ranges of each state (Correios): first CEP, last CEP and state
CEP_RANGES = [
    ("01000000", "19999999", "SP"),
    ("20000000", "28999999", "RJ"),
    ("29000000", "29999999", "ES"),
    ("30000000", "39999999", "MG"),
    ("40000000", "48999999", "BA"),
    ("49000000", "49999999", "SE"),
    ("50000000", "56999999", "PE"),
    ("57000000", "57999999", "AL"),
    ("58000000", "58999999", "PB"),
    ("59000000", "59999999", "RN"),
    ("60000000", "63999999", "CE"),
    ("64000000", "64999999", "PI"),
    ("65000000", "65999999", "MA"),
    ("66000000", "68899999", "PA"),
    ("68900000", "68999999", "AP"),
    ("69000000", "69299999", "AM"),
    ("69300000", "69399999", "RR"),
    ("69400000", "69899999", "AM"),
    ("69900000", "69999999", "AC"),
    ("70000000", "72799999", "DF"),
    ("72800000", "72999999", "GO"),
    ("73000000", "73699999", "DF"),
    ("73700000", "76799999", "GO"),
    ("76800000", "76999999", "RO"),
    ("77000000", "77999999", "TO"),
    ("78000000", "78899999", "MT"),
    ("79000000", "79999999", "MS"),
    ("80000000", "87999999", "PR"),
    ("88000000", "89999999", "SC"),
    ("90000000", "99999999", "RS"),
]

REGIONS = {
    "N": ("Norte", 1),
    "NE": ("Nordeste", 2),
    "SE": ("Sudeste", 3),
    "S": ("Sul", 4),
    "CO": ("Centro-Oeste", 5),
}


def convert_code_to_uf(code: str) -> str | None:
    """
    Converts a given IBGE code (2-digit string) to its corresponding UF (state abbreviation).

    This function takes a 2-digit IBGE code and returns the corresponding UF code.
    It handles all Brazilian states and the Federal District.

    Args:
        code (str): The 2-digit IBGE code to be converted.

    Returns:
        str or None: The UF code corresponding to the IBGE code,
            or None if the IBGE code is invalid.

    Example:
        >>> convert_code_to_uf('12')
        'AC'
        >>> convert_code_to_uf('33')
        'RJ'
        >>> convert_code_to_uf('99')
        >>>

    .. note::
       This function is deprecated and only provided for backward
       compatibility. Use `get_state_by_ibge_code` in new code.
    """
    if code not in UF_CODE.values:
        return None

    return UF_CODE(code).name


def convert_uf_to_name(uf: str) -> str | None:
    """
    Convert a Brazilian UF code (e.g., 'SP') to its full state name ('São Paulo').

    - The lookup is case-insensitive and ignores surrounding whitespace.
    - Returns ``None`` if the input is invalid or the UF code is not recognized.

    Args:
        uf (str): A two-letter UF code (e.g., 'RJ', 'sp').

    Returns:
        str | None: The full state name if found, or ``None`` if the code is invalid.

    Examples:
        >>> convert_uf_to_name('SP')
        'São Paulo'
        >>> convert_uf_to_name('rj')
        'Rio de Janeiro'

    .. note::
       This function is deprecated and only provided for backward
       compatibility. Use `get_state_name_by_code` in new code.
    """
    return get_state_name_by_code(uf)


def get_state_name_by_code(code: str) -> str | None:
    """
    Gets the name of a Brazilian state from its code. Case and surrounding
    whitespace are ignored.

    Args:
        code (str): The code of the state.

    Returns:
        str or None: The name, None if the code is not found.

    Example:
        >>> get_state_name_by_code("SP")
        'São Paulo'
        >>> get_state_name_by_code("rj")
        'Rio de Janeiro'
    """
    if not isinstance(code, str):
        return None

    uf = code.strip().upper()

    return UF[uf].value if uf in UF.names else None


def _normalize_text(text: str) -> str:
    """
    Normalize text by removing accents and normalizing whitespace.

    Args:
        text (str): The text to normalize.

    Returns:
        str: The normalized text in lowercase.
    """
    nfd = unicodedata.normalize("NFD", text)
    without_accents = "".join(
        char for char in nfd if unicodedata.category(char) != "Mn"
    )

    normalized_spaces = " ".join(without_accents.split())
    # In uppercase, "ß" would become "SS"
    return normalized_spaces.lower()


def convert_name_to_uf(state_name: str) -> str | None:
    """
    Convert a Brazilian state name to its UF code.

    This function takes the full name of a Brazilian state and returns its
    corresponding two-letter UF code. The comparison is case-insensitive and
    ignores accents.

    Args:
        state_name (str): The full name of the state (e.g., 'São Paulo', 'sao paulo').

    Returns:
        str | None: The UF code if found, or None if the state name is invalid.

    Examples:
        >>> convert_name_to_uf('São Paulo')
        'SP'
        >>> convert_name_to_uf('sao paulo')
        'SP'
        >>> convert_name_to_uf('Rio de Janeiro')
        'RJ'
        >>> convert_name_to_uf('rio de janeiro')
        'RJ'
        >>> convert_name_to_uf('Estado Inválido')
        >>>

    .. note::
       This function is deprecated and only provided for backward
       compatibility. Use `get_state_code_by_name` in new code.
    """
    return get_state_code_by_name(state_name)


def get_state_code_by_name(name: str) -> str | None:
    """
    Gets the code of a Brazilian state from its name. Accents, case and extra
    whitespace are ignored.

    Args:
        name (str): The name of the state.

    Returns:
        str or None: The code, None if the name is not found.

    Example:
        >>> get_state_code_by_name("São Paulo")
        'SP'
        >>> get_state_code_by_name("rio  grande do sul")
        'RS'
    """
    if not isinstance(name, str):
        return None

    normalized_name = _normalize_text(name)

    return next(
        (uf.name for uf in UF if _normalize_text(uf.value) == normalized_name),
        None,
    )


def get_states() -> list[State]:
    """
    Gets a list of all Brazilian states with their codes and names.

    Returns:
        list[State]: The list, empty if nothing is found.

    Example:
        >>> get_states()[0]
        {'code': 'AC',
         'name': 'Acre',
         'region_code': 'N',
         'region_name': 'Norte',
         'ibge_code': 12}
    """
    # The first digit of the IBGE code of a state is the code of its region.
    regions = {str(code): (uf, name) for uf, (name, code) in REGIONS.items()}

    return [
        {
            "code": uf.name,
            "name": uf.value,
            "region_code": regions[UF_CODE[uf.name].value[0]][0],
            "region_name": regions[UF_CODE[uf.name].value[0]][1],
            "ibge_code": int(UF_CODE[uf.name].value),
        }
        for uf in UF
    ]


def get_states_by_region(region_code: str) -> list[State]:
    """
    Gets the Brazilian states of a region (Grande Região).

    Args:
        region_code (str): The region: "N", "NE", "SE", "S" or "CO".

    Returns:
        list[State]: The list, empty if nothing is found.

    Example:
        >>> [state["code"] for state in get_states_by_region("S")]
        ['PR', 'RS', 'SC']
    """
    if not isinstance(region_code, str):
        return []

    region = region_code.strip().upper()

    return [state for state in get_states() if state["region_code"] == region]


def get_state_by_ibge_code(code: str | int) -> State | None:
    """
    Gets the Brazilian state whose 2-digit IBGE code ("cUF", the Código da
    Unidade da Federação) matches the given value.

    Args:
        code (str or int): The IBGE code of the state, with 2 digits.

    Returns:
        State or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_state_by_ibge_code("35")
        {'code': 'SP',
         'name': 'São Paulo',
         'region_code': 'SE',
         'region_name': 'Sudeste',
         'ibge_code': 35}
    """
    digits = _only_digits(code)

    if not digits:
        return None

    return next(
        (state for state in get_states() if state["ibge_code"] == int(digits)),
        None,
    )


def get_state_by_cep(cep: str | int) -> State | None:
    """
    Gets the Brazilian state a CEP belongs to, from the CEP ranges of each
    state.

    Args:
        cep (str or int): The CEP.

    Returns:
        State or None: The data, or None if the value is invalid or not found.

    Example:
        >>> get_state_by_cep("01310-100")
        {'code': 'SP',
         'name': 'São Paulo',
         'region_code': 'SE',
         'region_name': 'Sudeste',
         'ibge_code': 35}
    """
    digits = re.sub(SEPARATORS, "", str(cep)) if _is_code(cep) else ""

    if not re.fullmatch(r"[0-9]{8}", digits):
        return None

    uf = next(
        (uf for first, last, uf in CEP_RANGES if first <= digits <= last), None
    )

    return next((state for state in get_states() if state["code"] == uf), None)


def get_state_capital(uf: str) -> Municipality | None:
    """
    Gets the capital of a Brazilian state as a municipality.

    Args:
        uf (str): The two-letter code of the state.

    Returns:
        Municipality or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_state_capital("SP")
        {'code': '3550308', 'name': 'São Paulo', 'state_code': 'SP'}
    """
    federal_unit = uf.strip().upper() if isinstance(uf, str) else ""

    if federal_unit not in STATE_CAPITALS:
        return None

    name, code = STATE_CAPITALS[federal_unit]

    return {"code": code, "name": name, "state_code": federal_unit}


def get_timezone_by_state(uf: str) -> str | None:
    """
    Gets the IANA time zone database name (tzdata zone) for a Brazilian state.

    Args:
        uf (str): The two-letter code of the state.

    Returns:
        str or None: The time zone of the capital, or None if the state does
            not exist.

    Example:
        >>> get_timezone_by_state("AM")
        'America/Manaus'
    """
    if not isinstance(uf, str):
        return None

    return STATE_TIMEZONES.get(uf.strip().upper())


def get_regions() -> list[Region]:
    """
    Gets the five Brazilian regions (Grandes Regiões) with their codes and IBGE
    identifiers.

    Returns:
        list[Region]: The list, empty if nothing is found.

    Example:
        >>> get_regions()
        [{'code': 'N', 'name': 'Norte', 'ibge_code': 1},
         {'code': 'NE', 'name': 'Nordeste', 'ibge_code': 2},
         {'code': 'SE', 'name': 'Sudeste', 'ibge_code': 3},
         {'code': 'S', 'name': 'Sul', 'ibge_code': 4},
         {'code': 'CO', 'name': 'Centro-Oeste', 'ibge_code': 5}]
    """
    return [
        {"code": code, "name": name, "ibge_code": ibge_code}
        for code, (name, ibge_code) in REGIONS.items()
    ]
