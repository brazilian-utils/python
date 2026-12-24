import re

MAX_EMAIL_LENGTH = 254
MAX_LOCAL_PART_LENGTH = 64

# The local part has no dot at the start, at the end or next to another one.
# The domain follows the RFC 1035, and the last label can be an IDN.
EMAIL_REGEX = re.compile(
    r"(?!\.)(?!.*\.\.)[a-z0-9_'+\-.]*[a-z0-9_+-]"
    r"@(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+"
    r"(?:[a-z]{2,63}|xn--[a-z0-9-]{0,58}[a-z0-9])",
    re.IGNORECASE | re.ASCII,
)


def is_valid(email: str) -> bool:
    """
    Checks whether an email address is valid. It does not check if the address
    exists.

    Args:
        email (str): The email address.

    Returns:
        bool: True if it is valid, False otherwise.

    Example:
        >>> is_valid("brutils@brutils.com")
        True
        >>> is_valid("joao..silva@brutils.com")
        False
        >>> is_valid("invalid-email@brutils")
        False
    """
    return (
        isinstance(email, str)
        and len(email) <= MAX_EMAIL_LENGTH
        and email.find("@") <= MAX_LOCAL_PART_LENGTH
        and EMAIL_REGEX.fullmatch(email) is not None
    )
