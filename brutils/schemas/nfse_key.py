from typing import TypedDict


class NfseKeyInfo(TypedDict):
    municipality_code: str
    state_code: str
    generator_environment: int
    tax_id_type: str
    tax_id: str
    number: int
    year: int
    month: int
    code: str
    check_digit: int
