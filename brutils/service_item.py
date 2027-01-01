import re

from brutils._internals import SEPARATORS, _is_code, _load_data, _only_digits
from brutils.schemas.service_item import ServiceItem

SERVICE_ITEM_LENGTH = 4
SERVICE_ITEM_REGEX = re.compile(rf"[0-9]{{1,2}}{SEPARATORS}[0-9]{{2}}")


def is_valid(service_item: str | int) -> bool:
    """
    Checks whether a value is a subitem in force of the LC 116/2003 service
    list.

    Args:
        service_item (str or int): The service list item, such as "1.01".

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("1.01")
        True
        >>> is_valid("1.99")
        False
    """
    return (
        _is_code(service_item)
        and SERVICE_ITEM_REGEX.fullmatch(str(service_item).strip()) is not None
        and _normalize(service_item) in _load_data("service_item")
    )


def get_service_item(service_item: str | int) -> ServiceItem | None:
    """
    Looks up a subitem of the LC 116/2003 service list.

    Args:
        service_item (str or int): The service list item, such as "1.01".

    Returns:
        ServiceItem or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_service_item("1.01")
        {'code': '1.01',
         'description': 'Análise e desenvolvimento de sistemas.'}
    """
    if not is_valid(service_item):
        return None

    code = _normalize(service_item)

    return {
        "code": f"{int(code[:2])}.{code[2:]}",
        "description": _load_data("service_item")[code],
    }


def _normalize(service_item: str | int) -> str:
    """
    Convert a service item to the 4 digits used as key in the table.

    Args:
        service_item (str or int): The service item, such as "1.01".

    Returns:
        str: The 4 digits, such as "0101".
    """
    return _only_digits(service_item).zfill(SERVICE_ITEM_LENGTH)
