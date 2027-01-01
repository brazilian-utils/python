from decimal import Decimal
from typing import Literal

from brutils._internals import _is_finite

NUMBER_MAX_VALUE = 999_999_999_999_999

UNITS = (
    "zero um dois três quatro cinco seis sete oito nove dez onze doze treze "
    "quatorze quinze dezesseis dezessete dezoito dezenove"
).split()
FEMININE_UNITS = {1: "uma", 2: "duas"}
TENS = (
    "vinte trinta quarenta cinquenta sessenta setenta oitenta noventa"
).split()
HUNDREDS = (
    "cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos "
    "oitocentos novecentos"
).split()
SCALES = [
    ("", ""),
    ("mil", "mil"),
    ("milhão", "milhões"),
    ("bilhão", "bilhões"),
    ("trilhão", "trilhões"),
]


def convert_number_to_words(
    number: int | float | Decimal,
    gender: Literal["masculine", "feminine"] = "masculine",
) -> str:
    """
    Formats an integer as its Brazilian Portuguese cardinal number words ("por
    extenso").

    Args:
        number (int or float or Decimal): The number. Decimal places are
            ignored.
        gender (str, optional): "masculine" (default) or "feminine".

    Returns:
        str: The number in words, "" if it is invalid or larger than 999
            trillion.

    Example:
        >>> convert_number_to_words(1234)
        'mil duzentos e trinta e quatro'
        >>> convert_number_to_words(2, gender="feminine")
        'duas'
    """
    if (
        not isinstance(number, (int, float, Decimal))
        or isinstance(number, bool)
        or not _is_finite(number)
    ):
        return ""

    integer = int(number)

    if abs(integer) > NUMBER_MAX_VALUE:
        return ""

    words = _to_words(abs(integer), gender == "feminine")

    return f"menos {words}" if integer < 0 else words


def _to_words(number: int, feminine: bool) -> str:
    """
    Write a positive integer in words.

    Args:
        number (int): The number.
        feminine (bool): Whether to use the feminine ("duas", "duzentas").

    Returns:
        str: The number in words.
    """
    if number == 0:
        return UNITS[0]

    groups = []

    while number:
        number, group = divmod(number, 1000)
        groups.append(group)

    last = next(scale for scale, group in enumerate(groups) if group)
    words = ""

    for scale in reversed(range(len(groups))):
        group = groups[scale]

        if group == 0:
            continue

        if words:
            # "mil e cem", "mil e vinte", but "mil duzentos e trinta"
            needs_and = scale == last and (group < 100 or group % 100 == 0)
            words += " e " if needs_and else " "

        if scale == 1 and group == 1:
            words += SCALES[1][0]
            continue

        # Milhão, bilhão and trilhão are masculine nouns.
        words += _group_to_words(group, feminine and scale < 2)

        if scale:
            words += f" {SCALES[scale][group > 1]}"

    return words


def _group_to_words(number: int, feminine: bool) -> str:
    """
    Write a number from 1 to 999 in words.

    Args:
        number (int): The number.
        feminine (bool): Whether to use the feminine.

    Returns:
        str: The number in words.
    """
    if number == 100:
        return "cem"

    words = []
    hundreds, rest = divmod(number, 100)

    if hundreds:
        word = HUNDREDS[hundreds - 1]
        words.append(word.replace("os", "as") if feminine else word)

    if rest >= 20:
        tens, rest = divmod(rest, 10)
        words.append(TENS[tens - 2])

    if rest:
        unit = UNITS[rest]
        words.append(FEMININE_UNITS.get(rest, unit) if feminine else unit)

    return " e ".join(words)
