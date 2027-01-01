from datetime import date
from typing import TypedDict


class Holiday(TypedDict):
    name: str
    date: date
    type: str
