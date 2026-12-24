import math
from collections.abc import Callable
from json import loads
from queue import Empty, SimpleQueue
from random import randrange
from threading import Event, Thread
from time import monotonic
from typing import Any, Final, Literal
from unicodedata import normalize
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from brutils._internals import _apply_mask, _only_digits
from brutils.data.enums import UF
from brutils.exceptions import CEPNotFound, CEPServiceError, InvalidCEP
from brutils.ibge.uf import CEP_RANGES, get_state_by_cep
from brutils.schemas import Address, AddressInfo, CepAddressInfo
from brutils.text import remove_accents

CEP_LENGTH: Final[int] = 8

# The lowest CEP is 01000-000, so a smaller number is not one without its zero.
LOWEST_CEP: Final[int] = 1_000_000

RETRIES: Final[int] = 2
RETRY_DELAY: Final[float] = 0.25

MIN_ADDRESS_PART_LENGTH: Final[int] = 3

# FORMATTING
############


def remove_symbols(dirty: str) -> str:
    """
    Removes specific symbols from a given CEP (Postal Code).

    This function takes a CEP (Postal Code) as input and removes all occurrences
    of the '.' and '-' characters from it.

    Args:
        cep (str): The input CEP (Postal Code) containing symbols to be removed.

    Returns:
        str: A new string with the specified symbols removed.

    Example:
        >>> remove_symbols("123-45.678.9")
        "123456789"
        >>> remove_symbols("abc.xyz")
        "abcxyz"
    """

    return "".join(filter(lambda char: char not in ".-", dirty))


def format_cep(cep: str | int, pad: bool = False) -> str | None:
    """
    Formats a Brazilian CEP (Postal Code) into a standard format.

    This function takes a CEP (Postal Code) as input and, if it is a valid
    8-digit CEP, formats it into the standard "12345-678" format.

    Args:
        cep (str or int): The input CEP (Postal Code) to be formatted.
        pad (bool, optional): Whether to add the zeros missing on the left. The
            CEP is not validated then. Defaults to False.

    Returns:
        str: The formatted CEP in the "12345-678" format if it's valid,
             None if it's not valid.

    Example:
        >>> format_cep(1310200, pad=True)
        "01310-200"
        >>> format_cep("12345678")
        "12345-678"
        >>> format_cep("12345")
        None
    """

    if pad:
        return _apply_mask(_only_digits(cep), "00000-000", pad)

    return f"{cep[:5]}-{cep[5:8]}" if is_valid(cep) else None


def parse(cep: str | int) -> str:
    """
    Removes the formatting characters of a CEP and returns only the digits.

    Args:
        cep (str or int): The CEP.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("01310-200")
        '01310200'
    """
    return _only_digits(cep)[:8]


# OPERATIONS
############


def is_valid(cep: str) -> bool:
    """
    Checks if a CEP (Postal Code) is valid.

    To be considered valid, the input must be a string containing exactly 8
    digits.
    This function does not verify if the CEP is a real postal code; it only
    validates the format of the string.

    Args:
        cep (str): The string containing the CEP to be checked.

    Returns:
        bool: True if the CEP is valid (8 digits), False otherwise.

    Example:
        >>> is_valid("12345678")
        True
        >>> is_valid("12345")
        False
        >>> is_valid("abcdefgh")
        False

    Source:
        https://en.wikipedia.org/wiki/Código_de_Endereçamento_Postal
    """

    return isinstance(cep, str) and len(cep) == 8 and cep.isdigit()


def generate() -> str:
    """
    Generates a random 8-digit CEP (Postal Code) number as a string, inside
    the ranges of the states.

    Returns:
        str: A randomly generated 8-digit number.

    Example:
        >>> generate()
        "12345678"
    """
    ranges = [(int(first), int(last)) for first, last, _ in CEP_RANGES]
    position = randrange(sum(last - first + 1 for first, last in ranges))

    for first, last in ranges:
        size = last - first + 1

        if position < size:
            break

        position -= size

    return str(first + position).zfill(CEP_LENGTH)


# Reference: https://viacep.com.br/
def get_address_from_cep(
    cep: str, raise_exceptions: bool = False
) -> Address | None:
    """
    Fetches address information from a given CEP (Postal Code) using the ViaCEP API.

    Args:
        cep (str): The CEP (Postal Code) to be used in the search.
        raise_exceptions (bool, optional): Whether to raise exceptions when the CEP is invalid or not found. Defaults to False.

    Raises:
        InvalidCEP: When the input CEP is invalid.
        CEPNotFound: When the input CEP is not found.

    Returns:
        Address | None: An Address object (TypedDict) containing the address information if the CEP is found, None otherwise.

    Example:
        >>> get_address_from_cep("12345678")
        {
            "cep": "12345-678",
            "logradouro": "Rua Example",
            "complemento": "",
            "bairro": "Example",
            "localidade": "Example",
            "uf": "EX",
            "ibge": "1234567",
            "gia": "1234",
            "ddd": "12",
            "siafi": "1234"
        }

        >>> get_address_from_cep("abcdefg")
        None

        >>> get_address_from_cep("abcdefg", True)
        InvalidCEP: CEP 'abcdefg' is invalid.

        >>> get_address_from_cep("00000000", True)
        CEPNotFound: 00000000

    .. note::
       This function is deprecated and only provided for backward
       compatibility. Use `get_address_info_by_cep` in new code.
    """
    base_api_url = "https://viacep.com.br/ws/{}/json/"

    clean_cep = remove_symbols(cep)
    cep_is_valid = is_valid(clean_cep)

    if not cep_is_valid:
        if raise_exceptions:
            raise InvalidCEP(cep)

        return None

    try:
        with urlopen(base_api_url.format(clean_cep)) as f:
            response = f.read()
            data = loads(response)

            if data.get("erro", False):
                raise CEPNotFound(cep)

            return Address(**loads(response))

    except Exception as e:
        if raise_exceptions:
            raise CEPNotFound(cep) from e

        return None


def get_cep_information_from_address(
    federal_unit: str, city: str, street: str, raise_exceptions: bool = False
) -> list[Address] | None:
    """
    Fetches CEP (Postal Code) options from a given address using the ViaCEP API.

    Args:
        federal_unit (str): The two-letter abbreviation of the Brazilian state.
        city (str): The name of the city.
        street (str): The name (or substring) of the street.
        raise_exceptions (bool, optional): Whether to raise exceptions when the address is invalid or not found. Defaults to False.

    Raises:
        ValueError: When the input UF is invalid.
        CEPNotFound: When the input address is not found.

    Returns:
        list[Address] | None: A list of Address objects (TypedDict) containing the address information if the address is found, None otherwise.

    Example:
        >>> get_cep_information_from_address("EX", "Example", "Rua Example")
        [
            {
                "cep": "12345-678",
                "logradouro": "Rua Example",
                "complemento": "",
                "bairro": "Example",
                "localidade": "Example",
                "uf": "EX",
                "ibge": "1234567",
                "gia": "1234",
                "ddd": "12",
                "siafi": "1234"
            }
        ]

        >>> get_cep_information_from_address("A", "Example", "Rua Example")
        None

        >>> get_cep_information_from_address("XX", "Example", "Example", True)
        ValueError: Invalid UF: XX

        >>> get_cep_information_from_address("SP", "Example", "Example", True)
        CEPNotFound: SP - Example - Example

    .. note::
       This function is deprecated and only provided for backward
       compatibility. Use `get_cep_info_by_address` in new code.
    """
    if federal_unit in UF.values:
        federal_unit = UF(federal_unit).name

    if federal_unit not in UF.names:
        if raise_exceptions:
            raise ValueError(f"Invalid UF: {federal_unit}")

        return None

    base_api_url = "https://viacep.com.br/ws/{}/{}/{}/json/"

    parsed_city = (
        normalize("NFD", city)
        .encode("ascii", "ignore")
        .decode("utf-8")
        .replace(" ", "%20")
    )
    parsed_street = (
        normalize("NFD", street)
        .encode("ascii", "ignore")
        .decode("utf-8")
        .replace(" ", "%20")
    )

    try:
        with urlopen(
            base_api_url.format(federal_unit, parsed_city, parsed_street)
        ) as f:
            response = f.read()
            response = loads(response)

            if len(response) == 0:
                raise CEPNotFound(f"{federal_unit} - {city} - {street}")

            return [Address(**address) for address in response]

    except Exception as e:
        if raise_exceptions:
            raise CEPNotFound(f"{federal_unit} - {city} - {street}") from e

        return None


def get_address_info_by_cep(
    cep: str | int,
    providers: list[Literal["viacep", "widenet", "brasilapi"]] | None = None,
    timeout_ms: int | float | None = None,
) -> AddressInfo:
    """
    Fetches the address of a CEP from several services at the same time and
    returns the first answer. It uses the network.

    Args:
        cep (str or int): The CEP, with or without symbols.
        providers (list[str], optional): The services to ask: "viacep",
            "widenet" and "brasilapi". Defaults to ViaCEP and BrasilAPI.
        timeout_ms (int or float, optional): The maximum time to wait, in
            milliseconds. By default there is no limit.

    Returns:
        AddressInfo: The address, with the CEP in digits.

    Raises:
        InvalidCEP: If the CEP does not have 8 digits.
        ValueError: If there is no known service in the list or the time is not
            a positive number.
        CEPNotFound: If the CEP does not exist.
        CEPServiceError: If every service failed or the time ran out.

    Example:
        >>> get_address_info_by_cep("01310-100")
        {'cep': '01310100',
         'state': 'SP',
         'city': 'São Paulo',
         'neighborhood': 'Bela Vista',
         'street': 'Avenida Paulista'}
    """
    digits = _only_digits(cep)

    if isinstance(cep, int) and cep >= LOWEST_CEP:
        digits = digits.zfill(CEP_LENGTH)

    if len(digits) != CEP_LENGTH:
        raise InvalidCEP(cep)

    if providers is None:
        providers = ["viacep", "brasilapi"]

    fetchers = [PROVIDERS[name] for name in providers if name in PROVIDERS]

    if not fetchers:
        raise ValueError("No valid provider")

    if timeout_ms is None:
        return _race(fetchers, digits, None)

    if not math.isfinite(timeout_ms) or timeout_ms <= 0:
        raise ValueError(f"Invalid timeout: {timeout_ms}")

    return _race(fetchers, digits, timeout_ms / 1000)


def get_cep_info_by_address(
    federal_unit: str | None = None,
    city: str | None = None,
    street: str | None = None,
) -> list[CepAddressInfo]:
    """
    Looks up every CEP of a street in ViaCEP. It uses the network.

    Args:
        federal_unit (str): The code of the state.
        city (str): The name of the city, with at least 3 characters.
        street (str): The name of the street, or part of it, with at least 3
            characters.

    Returns:
        list[CepAddressInfo]: The records as ViaCEP returns them.

    Raises:
        ValueError: If the state, the city or the street is invalid.
        CEPNotFound: If there is no CEP for the address.
        CEPServiceError: If ViaCEP answers with an error.
        URLError: If the connection fails.

    Example:
        >>> get_cep_info_by_address(
        ...     "SP",
        ...     "São Paulo",
        ...     "Avenida Paulista")[0]["cep",
        ... )
        '01311-000'
    """
    uf = federal_unit.strip().upper() if isinstance(federal_unit, str) else ""

    if uf not in UF.names:
        raise ValueError(f"Invalid UF: {federal_unit}")

    parts = [remove_accents(part).strip() for part in (city, street)]

    if any(len(part) < MIN_ADDRESS_PART_LENGTH for part in parts):
        raise ValueError(
            "City and street are required, with at least 3 characters each"
        )

    path = "/".join(quote(part, safe="") for part in (uf, *parts))

    try:
        addresses = _fetch_json(f"https://viacep.com.br/ws/{path}/json/")
    except HTTPError as error:
        raise CEPServiceError(f"ViaCEP answered {error.code}") from error

    if not isinstance(addresses, list) or not addresses:
        raise CEPNotFound(f"{uf} - {city} - {street}")

    return addresses


class _AmbiguousNotFound(CEPNotFound):
    """A "not found" that can also be a failure of the provider."""


def _fetch_json(
    url: str, timeout: float | None = None, stop: Event | None = None
) -> Any:
    """
    Download a JSON document, trying again when the connection fails.

    Args:
        url (str): The URL.
        timeout (float, optional): The seconds to wait for each answer.
        stop (Event, optional): When it is set, there are no more attempts.

    Returns:
        Any: The document.
    """
    request = Request(url, headers={"User-Agent": "brutils"})
    options = {} if timeout is None else {"timeout": timeout}
    stop = stop or Event()

    for attempt in range(RETRIES + 1):
        try:
            with urlopen(request, **options) as response:
                return loads(response.read())
        except HTTPError:
            raise
        except (URLError, ConnectionError, TimeoutError):
            if attempt == RETRIES or stop.wait(RETRY_DELAY * (attempt + 1)):
                raise

    raise AssertionError("unreachable")  # pragma: no cover


def _build_address(cep: str, data: dict, *fields: str) -> AddressInfo:
    """
    Read the answer of a provider and check that it is about the CEP.

    Args:
        cep (str): The CEP that was asked for, with 8 digits.
        data (dict): The answer of the provider.
        *fields (str): The names of the CEP, the state, the city, the
            neighborhood and the street in the answer.

    Returns:
        AddressInfo: The address.
    """
    found_cep, state, city, neighborhood, street = (
        value if isinstance(value, str) else ""
        for value in map(data.get, fields)
    )
    digits = _only_digits(found_cep)
    expected_state = get_state_by_cep(cep)

    if (
        not digits
        or digits.zfill(CEP_LENGTH) != cep
        or (
            state and expected_state and state.upper() != expected_state["code"]
        )
    ):
        raise CEPNotFound(cep)

    return {
        "cep": digits,
        "state": state,
        "city": city,
        "neighborhood": neighborhood,
        "street": street,
    }


def _fetch_viacep(cep: str, timeout: float | None, stop: Event) -> AddressInfo:
    url = f"https://viacep.com.br/ws/{cep}/json/"
    data = _fetch_json(url, timeout, stop)

    if data.get("erro"):
        raise CEPNotFound(cep)

    return _build_address(
        cep, data, "cep", "uf", "localidade", "bairro", "logradouro"
    )


def _fetch_widenet(cep: str, timeout: float | None, stop: Event) -> AddressInfo:
    url = f"https://apps.widenet.com.br/busca-cep/api/cep/{cep}.json"
    data = _fetch_json(url, timeout, stop)

    if data.get("status") != 200 or data.get("ok") is not True:
        raise CEPNotFound(cep)

    return _build_address(
        cep, data, "code", "state", "city", "district", "address"
    )


def _fetch_brasilapi(
    cep: str, timeout: float | None, stop: Event
) -> AddressInfo:
    url = f"https://brasilapi.com.br/api/cep/v1/{cep}"

    try:
        data = _fetch_json(url, timeout, stop)
    except HTTPError as error:
        if error.code == 404:
            raise _AmbiguousNotFound(cep) from error

        raise

    if data.get("errors"):
        raise CEPNotFound(cep)

    return _build_address(
        cep, data, "cep", "state", "city", "neighborhood", "street"
    )


PROVIDERS: Final[
    dict[str, Callable[[str, float | None, Event], AddressInfo]]
] = {
    "viacep": _fetch_viacep,
    "widenet": _fetch_widenet,
    "brasilapi": _fetch_brasilapi,
}


def _race(
    fetchers: list[Callable[[str, float | None, Event], AddressInfo]],
    cep: str,
    timeout: float | None,
) -> AddressInfo:
    """
    Ask every provider at the same time and return the first address.

    Args:
        fetchers (list): The function of each provider.
        cep (str): The CEP, with 8 digits.
        timeout (float or None): The seconds to wait for an address.

    Returns:
        AddressInfo: The address.
    """
    results: SimpleQueue[AddressInfo | Exception] = SimpleQueue()
    stop = Event()
    deadline = None if timeout is None else monotonic() + timeout

    def run(fetcher: Callable) -> None:
        try:
            results.put(fetcher(cep, timeout, stop))
        except Exception as error:
            results.put(error)

    for fetcher in fetchers:
        Thread(target=run, args=(fetcher,), daemon=True).start()

    errors: list[Exception] = []

    try:
        while len(errors) < len(fetchers):
            result = results.get(
                timeout=None
                if deadline is None
                else max(deadline - monotonic(), 0)
            )

            if not isinstance(result, Exception):
                return result

            errors.append(result)
    except Empty:
        raise CEPServiceError(f"No provider answered in {timeout}s") from None
    finally:
        stop.set()

    # A 404 of BrasilAPI only means "not found" if nobody else failed.
    if any(type(error) is CEPNotFound for error in errors) or all(
        isinstance(error, CEPNotFound) for error in errors
    ):
        raise CEPNotFound(cep)

    raise CEPServiceError("Every provider failed") from errors[0]
