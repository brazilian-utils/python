from typing import TypedDict


class LegalNatureCategory(TypedDict):
    code: str
    description: str


class _LegalNatureRequired(TypedDict):
    code: str
    description: str
    category: LegalNatureCategory
    legacy: bool


class LegalNature(_LegalNatureRequired, total=False):
    current_code: str | None
