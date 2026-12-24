from brutils._internals import _is_code, _load_data, _pad_code
from brutils.schemas.cst_ibs_cbs import CstIbsCbs

CST_IBS_CBS_LENGTH = 3


def is_valid(cst: str | int) -> bool:
    """
    Checks whether a CST-IBS/CBS code exists in the official table.

    Args:
        cst (str or int): The CST-IBS/CBS code.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("410")
        True
        >>> is_valid("999")
        False
    """
    return _is_code(cst) and _pad_code(cst, CST_IBS_CBS_LENGTH) in _load_data(
        "cst_ibs_cbs"
    )


def get_cst_ibs_cbs(cst: str | int) -> CstIbsCbs | None:
    """
    Looks up a CST-IBS/CBS code in the official table.

    Args:
        cst (str or int): The CST-IBS/CBS code.

    Returns:
        CstIbsCbs or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_cst_ibs_cbs("410")
        {'code': '410', 'description': 'Imunidade e não incidência'}
    """
    if not is_valid(cst):
        return None

    code = _pad_code(cst, CST_IBS_CBS_LENGTH)

    return {"code": code, "description": _load_data("cst_ibs_cbs")[code]}
