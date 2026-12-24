from typing import TypedDict


class State(TypedDict):
    code: str
    name: str
    region_code: str
    region_name: str
    ibge_code: int


class Region(TypedDict):
    code: str
    name: str
    ibge_code: int
