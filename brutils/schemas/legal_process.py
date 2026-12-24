from typing import TypedDict


class LegalProcessInfo(TypedDict):
    sequential_number: str
    check_digits: str
    year: int
    segment: str
    segment_code: str
    tribunal_code: str
    origin_unit: str
