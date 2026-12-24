from typing import TypedDict


class IbanInfo(TypedDict):
    country_code: str
    check_digits: str
    bank_ispb: str
    branch: str
    account: str
    account_type: str
    owner: str
