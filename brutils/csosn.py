from brutils._internals import _is_code

CSOSN_CODES = "101 102 103 201 202 203 300 400 500 900".split()


def is_valid(csosn: str | int) -> bool:
    """
    Checks whether a CSOSN code is valid.

    Args:
        csosn (str or int): The CSOSN code.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("101")
        True
        >>> is_valid("104")
        False
    """
    return _is_code(csosn) and str(csosn).strip() in CSOSN_CODES
