from datetime import date, timedelta
from functools import lru_cache

from brutils._internals import NOT_GIVEN, _load_data
from brutils.data.enums import UF
from brutils.schemas.holiday import Holiday

HOLIDAYS_MIN_YEAR = 1900
HOLIDAYS_MAX_YEAR = 2099
SUNDAY = 6
SATURDAY = 5

# Holidays that move with Easter: (days from Easter, name, type)
EASTER_HOLIDAYS = [
    (-48, "Carnaval (segunda-feira)", "optional"),
    (-47, "Carnaval (terça-feira)", "optional"),
    (-2, "Sexta-feira Santa", "national"),
    (0, "Páscoa", "religious"),
    (60, "Corpus Christi", "optional"),
]

# The first round of the elections (Código Eleitoral, art. 380) is on the
# first Sunday of October since the EC 16/1997, except in 2020 (EC 107/2020).
ELECTION_HOLIDAY_NAME = "Eleições (primeiro turno)"
ELECTION_FIRST_YEAR = 1998
ELECTION_DATE_OVERRIDES = {2020: date(2020, 11, 15)}


def get_holidays(year: int | None = None, uf: str = NOT_GIVEN) -> list[Holiday]:
    """
    Gets all Brazilian holidays for a year.

    Each holiday is listed only in the years its law was in force. Municipal
    holidays are not included.

    Args:
        year (int, optional): The year, from 1900 to 2099.
        uf (str, optional): The two-letter code of the state whose holidays are
            included. Only the national ones count when it is not given, and
            None is invalid.

    Returns:
        list[Holiday]: The name, date and type ("national", "state", "optional"
            or "religious") of each holiday, in order.

    Example:
        >>> get_holidays(2024)[0]
        {'name': 'Ano novo',
         'date': datetime.date(2024, 1, 1),
         'type': 'national'}
        >>> [h["name"] for h in get_holidays(2024, "SP") if h["type"] == "state"]
        ['Revolução Constitucionalista']
    """
    if (
        not isinstance(year, int)
        or isinstance(year, bool)
        or not HOLIDAYS_MIN_YEAR <= year <= HOLIDAYS_MAX_YEAR
        or not _is_valid_uf(uf)
    ):
        return []

    return [
        {"name": name, "date": day, "type": type}
        for day, name, type in _list_holidays(year, _normalize_uf(uf))
    ]


def is_business_day(
    target_date: date,
    uf: str = NOT_GIVEN,
    include_optional: bool = True,
    include_saturday: bool = False,
) -> bool:
    """
    Checks whether a date is a Brazilian business day (dia útil).

    Args:
        target_date (date): The date.
        uf (str, optional): The two-letter code of the state whose holidays are
            included. Only the national ones count when it is not given, and
            None is invalid.
        include_optional (bool, optional): Whether optional holidays, such as
            Carnaval and Corpus Christi, are days off. Defaults to True.
        include_saturday (bool, optional): Whether Saturday is a business day.
            Defaults to False.

    Returns:
        bool: True for a business day, False otherwise or if the date or the
            state is invalid.

    Example:
        >>> is_business_day(date(2024, 7, 8))
        True
        >>> is_business_day(date(2024, 7, 9), uf="SP")
        False
    """
    if not _is_supported_date(target_date) or not _is_valid_uf(uf):
        return False

    if include_optional is None:
        include_optional = True

    weekday = target_date.weekday()

    if weekday == SUNDAY or (weekday == SATURDAY and not include_saturday):
        return False

    # Only the date matters, whatever the time of a datetime.
    day = date(target_date.year, target_date.month, target_date.day)

    return not any(
        holiday == day and (include_optional or type != "optional")
        for holiday, _, type in _list_holidays(day.year, _normalize_uf(uf))
    )


def add_business_days(
    target_date: date,
    amount: int | float,
    uf: str = NOT_GIVEN,
    include_optional: bool = True,
    include_saturday: bool = False,
) -> date | None:
    """
    Adds a number of Brazilian business days (dias úteis) to a date.

    Args:
        target_date (date): The date.
        amount (int or float): The number of business days. Negative numbers go
            the other way.
        uf (str, optional): The two-letter code of the state whose holidays are
            included. Only the national ones count when it is not given, and
            None is invalid.
        include_optional (bool, optional): Whether optional holidays, such as
            Carnaval and Corpus Christi, are days off. Defaults to True.
        include_saturday (bool, optional): Whether Saturday is a business day.
            Defaults to False.

    Returns:
        date or None: The date found, or None if a parameter is invalid.

    Example:
        >>> add_business_days(date(2024, 12, 24), 1)
        datetime.date(2024, 12, 26)
    """
    if (
        not _is_supported_date(target_date)
        or not _is_integer(amount)
        or not _is_valid_uf(uf)
    ):
        return None

    step = timedelta(days=1 if amount > 0 else -1)
    remaining = abs(int(amount))
    result = target_date

    while remaining:
        result += step

        if not _is_supported_date(result):
            return None

        if is_business_day(result, uf, include_optional, include_saturday):
            remaining -= 1

    return result


def sub_business_days(
    target_date: date,
    amount: int | float,
    uf: str = NOT_GIVEN,
    include_optional: bool = True,
    include_saturday: bool = False,
) -> date | None:
    """
    Subtracts a number of Brazilian business days (dias úteis) from a date.

    Args:
        target_date (date): The date.
        amount (int or float): The number of business days. Negative numbers go
            the other way.
        uf (str, optional): The two-letter code of the state whose holidays are
            included. Only the national ones count when it is not given, and
            None is invalid.
        include_optional (bool, optional): Whether optional holidays, such as
            Carnaval and Corpus Christi, are days off. Defaults to True.
        include_saturday (bool, optional): Whether Saturday is a business day.
            Defaults to False.

    Returns:
        date or None: The date found, or None if a parameter is invalid.

    Example:
        >>> sub_business_days(date(2024, 12, 26), 1)
        datetime.date(2024, 12, 24)
    """
    if not _is_integer(amount):
        return None

    return add_business_days(
        target_date, -amount, uf, include_optional, include_saturday
    )


def difference_in_business_days(
    later_date: date,
    earlier_date: date,
    uf: str = NOT_GIVEN,
    include_optional: bool = True,
    include_saturday: bool = False,
) -> int | None:
    """
    Counts the number of Brazilian business days (dias úteis) between two
    dates.

    Args:
        later_date (date): The later date.
        earlier_date (date): The earlier date.
        uf (str, optional): The two-letter code of the state whose holidays are
            included. Only the national ones count when it is not given, and
            None is invalid.
        include_optional (bool, optional): Whether optional holidays, such as
            Carnaval and Corpus Christi, are days off. Defaults to True.
        include_saturday (bool, optional): Whether Saturday is a business day.
            Defaults to False.

    Returns:
        int or None: The number of business days, negative if the dates are
            swapped, or None if a parameter is invalid. The earlier date
            counts, the later one does not.

    Example:
        >>> difference_in_business_days(
        ...     date(2024, 12, 31),
        ...     date(2024, 12, 23),
        ... )
        5
    """
    if (
        not _is_supported_date(later_date)
        or not _is_supported_date(earlier_date)
        or not _is_valid_uf(uf)
    ):
        return None

    days = later_date.toordinal() - earlier_date.toordinal()
    step = 1 if days > 0 else -1

    return step * sum(
        is_business_day(
            date.fromordinal(earlier_date.toordinal() + step * offset),
            uf,
            include_optional,
            include_saturday,
        )
        for offset in range(abs(days))
    )


def _is_supported_date(value: object) -> bool:
    """
    Tell whether a value is a date in the years the holidays are known for.

    Args:
        value (object): The value to be checked.

    Returns:
        bool: True for a date or datetime from 1900 to 2099.
    """
    return (
        isinstance(value, date)
        and HOLIDAYS_MIN_YEAR <= value.year <= HOLIDAYS_MAX_YEAR
    )


def _is_integer(value: object) -> bool:
    if isinstance(value, float):
        return value.is_integer()

    return isinstance(value, int) and not isinstance(value, bool)


def _is_valid_uf(uf: object) -> bool:
    return uf is NOT_GIVEN or (
        isinstance(uf, str) and _normalize_uf(uf) in UF.names
    )


def _normalize_uf(uf: str) -> str | None:
    return None if uf is NOT_GIVEN else uf.strip().upper()


@lru_cache(maxsize=None)
def _list_holidays(
    year: int, uf: str | None
) -> tuple[tuple[date, str, str], ...]:
    """
    List the holidays of a year.

    Args:
        year (int): The year.
        uf (str or None): The state, or None for the national holidays only.

    Returns:
        tuple: The (date, name, type) of each holiday, in order of date.
    """
    easter = _get_easter(year)
    holidays = [
        (date(year, rule["month"], rule["day"]), rule["name"], "national")
        for rule in _load_data("national_holidays")
        if _is_in_force(rule, year)
    ]

    if year >= ELECTION_FIRST_YEAR and year % 2 == 0:
        election = ELECTION_DATE_OVERRIDES.get(
            year, _get_first_sunday(year, 10)
        )
        holidays.append((election, ELECTION_HOLIDAY_NAME, "national"))

    holidays.extend(
        (easter + timedelta(days=offset), name, type)
        for offset, name, type in EASTER_HOLIDAYS
    )

    for rule in _load_data("state_holidays").get(uf, []):
        if not _is_in_force(rule, year):
            continue

        day, name = _get_date(rule, year), rule["name"]
        # A state may turn an optional holiday, such as Carnaval, into its own.
        holidays = [item for item in holidays if item[:2] != (day, name)]
        holidays.append((day, name, rule.get("type", "state")))

    return tuple(sorted(holidays, key=lambda item: item[0]))


def _is_in_force(rule: dict, year: int) -> bool:
    """
    Tell whether a holiday exists in a year.

    Args:
        rule (dict): The rule, with the first year ("since") and the first
            year without the holiday ("until"), both optional.
        year (int): The year.

    Returns:
        bool: True if the holiday exists in the year.
    """
    return rule.get("since", year) <= year < rule.get("until", year + 1)


def _get_date(rule: dict, year: int) -> date:
    """
    Calculate the date of a state holiday.

    Args:
        rule (dict): The rule of the holiday.
        year (int): The year.

    Returns:
        date: The date of the holiday.
    """
    if "easter_offset" in rule:
        day = _get_easter(year) + timedelta(days=rule["easter_offset"])
    elif "first_sunday_of_month" in rule:
        day = _get_first_sunday(year, rule["first_sunday_of_month"])
    else:
        day = date(year, rule["month"], rule["day"])

    if rule.get("move_to_next_sunday"):
        return day + timedelta(days=SUNDAY - day.weekday())

    if rule.get("move_to_long_weekend"):
        # From Tuesday to Monday and from Thursday to Friday
        return day + timedelta(days={1: -1, 3: 1}.get(day.weekday(), 0))

    return day


def _get_first_sunday(year: int, month: int) -> date:
    first = date(year, month, 1)

    return first + timedelta(days=SUNDAY - first.weekday())


def _get_easter(year: int) -> date:
    """
    Calculate the date of Easter with the Meeus/Jones/Butcher algorithm.

    Args:
        year (int): The year.

    Returns:
        date: The Easter Sunday.
    """
    a = year % 19
    b, c = divmod(year, 100)
    d, e = divmod(b, 4)
    g = (b - (b + 8) // 25 + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    weekday = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * weekday) // 451
    month, day = divmod(h + weekday - 7 * m + 114, 31)

    return date(year, month, day + 1)
