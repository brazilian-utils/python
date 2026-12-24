from typing import TypedDict


class AreaCodeInfo(TypedDict):
    area_code: int
    state_code: str
    state_name: str
    region_code: str
    region_name: str
    state_codes: list[str]
