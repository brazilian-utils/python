from typing import TypedDict


class VoterIdInfo(TypedDict):
    sequential_number: str
    federative_union: str
    state_code: str | None
    check_digits: str
