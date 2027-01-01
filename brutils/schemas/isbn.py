from typing import TypedDict


class IsbnInfo(TypedDict):
    isbn: str
    prefix: str
    registration_group: str
    registrant: str
    publication: str
    check_digit: int
    agency: str
    is_brazilian: bool
