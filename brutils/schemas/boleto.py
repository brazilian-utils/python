from datetime import date
from typing import TypedDict


class _BoletoInfoRequired(TypedDict):
    amount: int
    expiration_date: date | None
    bank_code: str


class BoletoInfo(_BoletoInfoRequired, total=False):
    ispb: str
    type: str
    segment: int
    value: float
    has_effective_value: bool
