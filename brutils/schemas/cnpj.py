from typing import TypedDict


class CnpjInfo(TypedDict):
    root: str
    branch: str
    check_digits: str
    is_initial_headquarters: bool
