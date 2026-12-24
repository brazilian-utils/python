from typing import TypedDict


class CpfInfo(TypedDict):
    base: str
    fiscal_region: str
    states: list[str]
    check_digits: str
