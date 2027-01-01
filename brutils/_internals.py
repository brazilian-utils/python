"""Private helpers shared by the utilities. Nothing here is public API."""

import json
import math
import os
import re
from functools import lru_cache
from random import choices
from string import digits as ascii_digits
from typing import Any, Final

DATA_DIR: Final[str] = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data"
)

# Separators tolerated between the groups of a masked value.
SEPARATORS: Final[str] = r"[\s.\-/]*"

# Largest integer a JSON number carries without losing precision.
MAX_SAFE_INTEGER: Final[int] = 2**53 - 1


class _NotGiven:
    def __repr__(self) -> str:
        return "NOT_GIVEN"


# Default of an optional parameter that refuses None, as any other wrong value.
NOT_GIVEN: Final[Any] = _NotGiven()


def _is_code(value: object) -> bool:
    """
    Tell whether a value can be read as a code: a string, or an integer from
    zero up to MAX_SAFE_INTEGER. Booleans and floats are refused.
    """
    if isinstance(value, str):
        return True

    return (
        isinstance(value, int)
        and not isinstance(value, bool)
        and 0 <= value <= MAX_SAFE_INTEGER
    )


def _only_digits(value: object) -> str:
    """Return the ASCII digits of a value, or "" when it is not a code."""
    return re.sub(r"[^0-9]", "", str(value)) if _is_code(value) else ""


def _only_alphanumeric(value: object) -> str:
    """Return the ASCII letters (upper-cased) and digits of a value."""
    if not _is_code(value):
        return ""

    return re.sub(r"[^0-9A-Za-z]", "", str(value)).upper()


def _apply_mask(value: str, pattern: str, pad: bool | None = False) -> str:
    """
    Apply a mask as far as the value goes. In the pattern, "0" takes the next
    character of the value, "*" hides it, and anything else is a separator.
    """
    if not value:
        return ""

    if pad:
        value = value.zfill(sum(char in "0*" for char in pattern))

    masked = ""
    position = 0

    for char in pattern:
        if position >= len(value):
            break

        if char in "0*":
            masked += "*" if char == "*" else value[position]
            position += 1
        else:
            masked += char

    return masked


def _pad_code(value: str | int, length: int) -> str:
    """Restore the leading zeros of a code written only with digits."""
    code = str(value).strip()

    return code.zfill(length) if re.fullmatch(r"[0-9]+", code) else code


def _is_finite(value: Any) -> bool:
    """
    Tell whether a number is finite. An integer too large for a float counts as
    infinite, and a signaling NaN as a NaN: math.isfinite() raises for them.
    """
    try:
        return math.isfinite(value)
    except (OverflowError, ValueError):
        return False


def _is_ascii_digits(value: object) -> bool:
    """
    Tell whether a value is a string made only of 0-9. str.isdigit() alone also
    takes "²" and the digits of other alphabets.
    """
    return isinstance(value, str) and value.isascii() and value.isdigit()


def _is_repeated(value: str) -> bool:
    """Tell whether every character of a value is the same."""
    return len(set(value)) == 1


def _random_digits(length: int) -> str:
    """Return a random string of digits."""
    return "".join(choices(ascii_digits, k=length))


def _weighted_sum(digits: str, weights: Any) -> int:
    """Add up each digit multiplied by the weight in the same position."""
    return sum(int(digit) * weight for digit, weight in zip(digits, weights))


def _mod10(digits: str) -> int:
    """Return the modulus 10 (Luhn) check digit of a string of digits."""
    total = 0

    for index, digit in enumerate(reversed(digits)):
        product = int(digit) * (2 if index % 2 == 0 else 1)
        total += product - 9 if product > 9 else product

    return -total % 10


def _mod11_remainder(value: str, max_weight: int = 9) -> int:
    """
    Return the modulus 11 remainder of a value, with weights from 2 up to
    max_weight, right to left. Letters count as their ASCII code minus 48.
    """
    span = max_weight - 1

    return (
        sum(
            (ord(char) - 48) * (2 + index % span)
            for index, char in enumerate(reversed(value))
        )
        % 11
    )


@lru_cache(maxsize=None)
def _load_data(name: str) -> Any:
    """Read (once) a JSON file of brutils/data. Do not change the result."""
    with open(os.path.join(DATA_DIR, f"{name}.json"), encoding="utf-8") as file:
        return json.load(file)
