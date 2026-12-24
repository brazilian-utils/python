import math
import re
from decimal import ROUND_DOWN, Decimal, InvalidOperation

from num2words import num2words

DEFAULT_PRECISION = 2
MAX_PRECISION = 20


def format_currency(value: float | int | str | Decimal) -> str | None:
    """
    Format a numeric value as Brazilian currency (R$).

    Args:
        value: The numeric value to format. Accepts float, int, str, or Decimal.

    Returns:
        Formatted currency string (e.g., "R$ 1.234,56") or None if invalid.

    Example:
        >>> format_currency(1234.56)
        'R$ 1.234,56'
        >>> format_currency(0)
        'R$ 0,00'
        >>> format_currency(-9876.54)
        'R$ -9.876,54'
        >>> format_currency("invalid")
        None
    """
    try:
        decimal_value = Decimal(value)
        rounded_value = f"{decimal_value:,.2f}"

        # A negative value that rounds to zero has no sign
        if rounded_value == "-0.00":
            rounded_value = "0.00"

        formatted_value = (
            f"R$ {rounded_value}".replace(",", "_")
            .replace(".", ",")
            .replace("_", ".")
        )
        return formatted_value
    except (InvalidOperation, TypeError, ValueError):
        return None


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

    # The last separator is the decimal one if few digits come after it.
    match = re.search(r"[.,]([0-9]*)$", cleaned)

    if match is None:
        decimals = precision
    elif len(match[1]) <= max(2, precision):
        decimals = len(match[1])
    else:
        decimals = 0

    return sign * float(Decimal(digits).scaleb(-decimals)) or 0.0


def _clamp_precision(precision: object) -> int:
    """Return the number of decimal places to use: 0 to 20, or the default."""
    if (
        not isinstance(precision, (int, float))
        or isinstance(precision, bool)
        or not math.isfinite(precision)
    ):
        return DEFAULT_PRECISION

    return min(max(int(precision), 0), MAX_PRECISION)
