import re
from datetime import date, datetime
from typing import Literal

from num2words import num2words

from brutils._internals import NOT_GIVEN
from brutils.data.enums.months import MonthsEnum
from brutils.holiday import get_holidays
from brutils.number import convert_number_to_words

DATE_REGEX = re.compile(r"^\d{2}/\d{2}/\d{4}$")

BR_DATE_REGEX = re.compile("([0-9]{2})/([0-9]{2})/([0-9]{4})")
ISO_DATE_REGEX = re.compile("([0-9]{4})-([0-9]{2})-([0-9]{2})")

MONTHS = (
    "janeiro fevereiro março abril maio junho julho agosto setembro outubro "
    "novembro dezembro"
).split()
WEEKDAYS = [
    "segunda-feira",
    "terça-feira",
    "quarta-feira",
    "quinta-feira",
    "sexta-feira",
    "sábado",
    "domingo",
]


def is_holiday(target_date: date | None = None, uf: str = NOT_GIVEN) -> bool:
    """
    Checks whether a date is a holiday in Brazil, including the optional and
    the religious ones of get_holidays. Municipal holidays are not included.

    Args:
        target_date (date, optional): The date, from 1900 to 2099.
        uf (str, optional): The code of the state whose holidays are included.
            Only the national ones count when it is not given, and None is
            invalid.

    Returns:
        bool: True for a holiday, False otherwise or if a value is invalid.

    Example:
        >>> is_holiday(date(2024, 1, 1))
        True
        >>> is_holiday(date(2024, 1, 2))
        False
        >>> is_holiday(date(2024, 7, 9), uf="SP")
        True
    """
    if not isinstance(target_date, date):
        return False

    day = date(target_date.year, target_date.month, target_date.day)

    return any(holiday["date"] == day for holiday in get_holidays(day.year, uf))


def convert_date_to_text(date: str) -> str | None:
    """
    Converts a given date in Brazilian format (dd/mm/yyyy) to its textual representation.

    This function takes a date as a string in the format dd/mm/yyyy and converts it
    to a string with the date written out in Brazilian Portuguese, including the full
    month name and the year.

    Args:
        date (str): The date to be converted into text. Expected format: dd/mm/yyyy.

    Returns:
        str | None: A string with the date written out in Brazilian Portuguese,
        or None if the date is invalid.


    .. note::
       This function is deprecated and only provided for backward
       compatibility. Use `convert_date_to_words` in new code.
    """
    if not DATE_REGEX.match(date):
        return None

    try:
        dt = datetime.strptime(date, "%d/%m/%Y")
    except ValueError:
        return None

    day, month, year = dt.day, dt.month, dt.year

    day_str = "Primeiro" if day == 1 else num2words(day, lang="pt")
    month_enum = MonthsEnum(month)
    year_str = num2words(year, lang="pt")

    return f"{day_str.capitalize()} de {month_enum.month_name} de {year_str}"


def convert_date_to_words(
    date: date | str,
    style: Literal["full", "month"] = "full",
    weekday: bool = False,
) -> str:
    """
    Writes a date in words.

    Args:
        date (date or str): The date. A string has the format "dd/mm/yyyy" or
            "yyyy-mm-dd".
        style (str, optional): "full" (default) writes everything in words,
            "month" only the month.
        weekday (bool, optional): Whether to start with the day of the week.
            Defaults to False.

    Returns:
        str: The date in lowercase words, "" if it is invalid.

    Example:
        >>> convert_date_to_words("01/03/2024")
        'primeiro de março de dois mil e vinte e quatro'
        >>> convert_date_to_words("2024-03-01", style="month")
        '1º de março de 2024'
        >>> convert_date_to_words("01/03/2024", style="month", weekday=True)
        'sexta-feira, 1º de março de 2024'
    """
    day = _parse_date(date)

    if day is None:
        return ""

    if style == "month":
        day_words = "1º" if day.day == 1 else str(day.day)
        year_words = str(day.year)
    else:
        day_words = (
            "primeiro" if day.day == 1 else convert_number_to_words(day.day)
        )
        year_words = convert_number_to_words(day.year)

    words = f"{day_words} de {MONTHS[day.month - 1]} de {year_words}"

    return f"{WEEKDAYS[day.weekday()]}, {words}" if weekday is True else words


def _parse_date(value: date | str) -> date | None:
    """
    Read a date written as "dd/mm/yyyy" or "yyyy-mm-dd".

    Args:
        value (date or str): The date.

    Returns:
        date or None: The date, None if it is invalid.
    """
    if isinstance(value, date):
        return value

    if not isinstance(value, str):
        return None

    if match := BR_DATE_REGEX.fullmatch(value):
        day, month, year = map(int, match.groups())
    elif match := ISO_DATE_REGEX.fullmatch(value):
        year, month, day = map(int, match.groups())
    else:
        return None

    try:
        return date(year, month, day)
    except ValueError:
        return None
