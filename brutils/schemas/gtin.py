from typing import TypedDict


class GtinInfo(TypedDict):
    type: str
    length: int
    prefix: str
    is_brazilian: bool
    is_restricted_circulation: bool
    check_digit: int
