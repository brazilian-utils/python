from brutils import cei
from brutils._internals import _apply_mask, _only_digits

CNO_LENGTH = 12

# FORMATTING
############


def format_cno(cno: str | int, pad: bool = False) -> str:
    """
    Formats a CNO number with the official mask.

    Args:
        cno (str or int): The CNO.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_cno("110840168062")
        '11.084.01680/62'
    """
    return _apply_mask(_only_digits(cno), "00.000.00000/00", pad)


def parse(cno: str | int) -> str:
    """
    Removes the formatting characters of a CNO and returns only the digits.

    Args:
        cno (str or int): The CNO.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("11.084.01680/62")
        '110840168062'
    """
    return _only_digits(cno)[:CNO_LENGTH]


# OPERATIONS
############


def is_valid(cno: str | int) -> bool:
    """
    Validates a CNO number, the registration of a construction work with the
    Receita Federal.

    Args:
        cno (str or int): The CNO.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("11.084.01680/62")
        True
        >>> is_valid("11.084.01680/63")
        False
    """
    # The CNO replaced the CEI of construction works and kept its algorithm.
    return cei.is_valid(cno)
