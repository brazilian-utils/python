import re
from decimal import ROUND_DOWN, Decimal, InvalidOperation

from num2words import num2words

from brutils._internals import MAX_SAFE_INTEGER, _is_finite
from brutils.number import NUMBER_MAX_VALUE, convert_number_to_words

DEFAULT_PRECISION = 2
MAX_PRECISION = 20


def format_currency(
    value: float | int | str | Decimal,
    symbol: bool = True,
    precision: int | float = 2,
) -> str | None:
    """
    Format a numeric value as Brazilian currency (R$).

    Args:
        value: The numeric value to format. Accepts float, int, str, or Decimal.
        symbol: Whether to add the R$ symbol. Defaults to True.
        precision: The number of decimal places, from 0 to 20. Defaults to 2.

    Returns:
        Formatted currency string (e.g., "R$ 1.234,56") or None if invalid.

    Example:
        >>> format_currency(1234.56)
        'R$ 1.234,56'
        >>> format_currency(0)
        'R$ 0,00'
        >>> format_currency(-9876.54)
        'R$ -9.876,54'
        >>> format_currency(1234.5, symbol=False, precision=3)
        '1.234,500'
        >>> format_currency("invalid")
        None
    """
    precision = _clamp_precision(precision)

    try:
        rounded_value = f"{Decimal(value):,.{precision}f}"
    except (InvalidOperation, TypeError, ValueError):
        return None

    # A negative value that rounds to zero has no sign
    if re.fullmatch("-[0.,]+", rounded_value):
        rounded_value = rounded_value[1:]

    formatted_value = (
        rounded_value.replace(",", "_").replace(".", ",").replace("_", ".")
    )

    return f"R$ {formatted_value}" if symbol else formatted_value


def convert_real_to_text(amount: Decimal | float | int | str) -> str | None:
    """
    Convert a monetary value in Brazilian Reais to textual representation.

    Args:
        amount: Monetary value to convert. Accepts Decimal, float, int, or str.

    Returns:
        Textual representation in Brazilian Portuguese, or None if invalid.

    Note:
        - Values are rounded down to 2 decimal places
        - Maximum supported value is 1 quadrillion reais
        - Negative values are prefixed with "Menos"

    Example:
        >>> convert_real_to_text(1523.45)
        'Mil, quinhentos e vinte e três reais e quarenta e cinco centavos'
        >>> convert_real_to_text(1.00)
        'Um real'
        >>> convert_real_to_text(0.50)
        'Cinquenta centavos'
        >>> convert_real_to_text(0.00)
        'Zero reais'

    .. note::
       This function is deprecated and only provided for backward
       compatibility. Use `convert_currency_to_words` in new code.
    """
    try:
        amount = Decimal(str(amount)).quantize(
            Decimal("0.01"), rounding=ROUND_DOWN
        )
    except (InvalidOperation, TypeError, ValueError):
        return None

    if amount.is_nan() or amount.is_infinite():
        return None

    if abs(amount) > Decimal("1000000000000000.00"):  # 1 quadrillion
        return None

    negative = amount < 0
    amount = abs(amount)

    reais = int(amount)
    centavos = int((amount - reais) * 100)

    parts = []

    if reais > 0:
        """
        Note:
        Although the `num2words` library provides a "to='currency'" feature, it has known
        issues with the representation of "zero reais" and "zero centavos". Therefore, this
        implementation uses only the traditional number-to-text conversion for better accuracy.
        """
        reais_text = num2words(reais, lang="pt_BR")
        currency_text = "real" if reais == 1 else "reais"
        conector = "de " if reais_text.endswith(("lhão", "lhões")) else ""
        parts.append(f"{reais_text} {conector}{currency_text}")

    if centavos > 0:
        centavos_text = f"{num2words(centavos, lang='pt_BR')} {'centavo' if centavos == 1 else 'centavos'}"
        if reais > 0:
            parts.append(f"e {centavos_text}")
        else:
            parts.append(centavos_text)

    if reais == 0 and centavos == 0:
        parts.append("Zero reais")

    result = " ".join(parts)
    if negative:
        result = f"Menos {result}"

    return result.capitalize()


def convert_currency_to_words(amount: int | float | Decimal) -> str:
    """
    Writes an amount in reais in words. Digits past the cents are dropped.

    Args:
        amount (int or float or Decimal): The amount.

    Returns:
        str: The amount in lowercase words, "" if it is invalid.

    Example:
        >>> convert_currency_to_words(1523.45)
        'mil quinhentos e vinte e três reais e quarenta e cinco centavos'
        >>> convert_currency_to_words(-1)
        'menos um real'
        >>> convert_currency_to_words(1000000)
        'um milhão de reais'
    """
    if (
        not isinstance(amount, (int, float, Decimal))
        or isinstance(amount, bool)
        or not _is_finite(amount)
    ):
        return ""

    absolute = abs(Decimal(str(amount)))
    reais = int(absolute)
    centavos = int((absolute - reais) * 100)

    if reais > NUMBER_MAX_VALUE:
        return ""

    # From this value on, a float does not have room for the cents.
    if isinstance(amount, float) and absolute * 100 > MAX_SAFE_INTEGER:
        centavos = 0

    if not reais and not centavos:
        return "zero reais"

    parts = []

    if reais:
        words = convert_number_to_words(reais)
        connector = "de " if words.endswith(("lhão", "lhões")) else ""
        currency = "real" if reais == 1 else "reais"
        parts.append(f"{words} {connector}{currency}")

    if centavos:
        words = convert_number_to_words(centavos)
        parts.append(f"{words} {'centavo' if centavos == 1 else 'centavos'}")

    text = " e ".join(parts)

    return f"menos {text}" if amount < 0 else text


def parse_currency(value: str, precision: int | float = 2) -> float:
    """
    Parses a string in Brazilian currency format into a number.

    Args:
        value (str): The text, such as "R$ 1.234,56".
        precision (int or float, optional): The number of decimal places of a
            text without separators: "123456" is 1234.56. Defaults to 2.

    Returns:
        float: The number, 0.0 if the text has no digits.

    Example:
        >>> parse_currency("R$ 1.234,56")
        1234.56
        >>> parse_currency("-10,5")
        -10.5
    """
    if not isinstance(value, str):
        return 0.0

    precision = _clamp_precision(precision)
    # A minus sign counts only before the first digit.
    sign = -1 if "-" in re.split(r"[0-9]", value, maxsplit=1)[0] else 1
    cleaned = re.sub(r"[^0-9.,]", "", value)
    digits = re.sub(r"[.,]", "", cleaned)

    if not digits:
        return 0.0

    # The last separator is the decimal one if few digits come after it. The
    # punctuation that ends the text does not count: "R$ 10,00." is 10.
    groups = re.split(r"[.,]", cleaned.rstrip(".,"))

    if cleaned == digits:
        decimals = precision
    elif len(groups) > 1 and len(groups[-1]) <= max(2, precision):
        decimals = len(groups[-1])
    else:
        decimals = 0

    return sign * float(Decimal(digits).scaleb(-decimals)) or 0.0


def _clamp_precision(precision: object) -> int:
    """Return the number of decimal places to use: 0 to 20, or the default."""
    if (
        not isinstance(precision, (int, float))
        or isinstance(precision, bool)
        or not _is_finite(precision)
    ):
        return DEFAULT_PRECISION

    return min(max(int(precision), 0), MAX_PRECISION)
