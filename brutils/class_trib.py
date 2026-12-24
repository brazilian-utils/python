from brutils._internals import NOT_GIVEN, _is_code, _load_data, _pad_code
from brutils.schemas.class_trib import ClassTrib

CLASS_TRIB_LENGTH = 6
CST_LENGTH = 3


def is_valid(class_trib: str | int, cst: str | int = NOT_GIVEN) -> bool:
    """
    Checks whether a cClassTrib code exists in the official table, optionally
    together with its CST-IBS/CBS.

    Args:
        class_trib (str or int): The cClassTrib code.
        cst (str or int, optional): The CST-IBS/CBS the code must belong to.
            Any CST is accepted when it is not given, and None is invalid.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("200001")
        True
        >>> is_valid("200001", cst="000")
        False
    """
    if not _is_code(class_trib):
        return False

    code = _pad_code(class_trib, CLASS_TRIB_LENGTH)

    if code not in _load_data("class_trib"):
        return False

    if cst is NOT_GIVEN:
        return True

    # The first 3 digits of the cClassTrib are its CST.
    return _is_code(cst) and code[:CST_LENGTH] == _pad_code(cst, CST_LENGTH)


def get_class_trib(class_trib: str | int) -> ClassTrib | None:
    """
    Looks up a cClassTrib code in the official table.

    Args:
        class_trib (str or int): The cClassTrib code.

    Returns:
        ClassTrib or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_class_trib("410999")
        {'code': '410999',
         'cst': '410',
         'name': 'Operações não onerosas sem previsão de tributação, não '
                 'especificadas anteriormente',
         'description': 'Operações não onerosas sem previsão de '
                        'tributação, não especificadas anteriormente, '
                        'observado o art. 4º da Lei Complementar nº 214, '
                        'de 2025.'}
    """
    if not is_valid(class_trib):
        return None

    code = _pad_code(class_trib, CLASS_TRIB_LENGTH)
    name, description = _load_data("class_trib")[code]

    return {
        "code": code,
        "cst": code[:CST_LENGTH],
        "name": name,
        "description": description,
    }
