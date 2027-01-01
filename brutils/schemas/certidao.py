from typing import TypedDict


class CertidaoInfo(TypedDict):
    registry_cns: str
    acervo: str
    service: str
    year: int
    type: str
    type_code: int
    book: str
    page: str
    term: str
    check_digits: str
