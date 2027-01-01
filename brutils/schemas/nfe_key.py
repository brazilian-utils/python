from typing import TypedDict


class _NfeKeyInfoRequired(TypedDict):
    state_code: str
    year: int
    month: int
    tax_id: str
    model: str
    series: int
    number: int
    emission_type: int
    code: str
    check_digit: int


class NfeKeyInfo(_NfeKeyInfoRequired, total=False):
    authorization_site: int
