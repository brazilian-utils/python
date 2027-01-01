from typing import TypedDict


class _PixPayloadInfoRequired(TypedDict):
    merchant_name: str
    merchant_city: str
    point_of_initiation: str


class PixPayloadInfo(_PixPayloadInfoRequired, total=False):
    key: str
    url: str
    description: str
    withdrawal_facilitator: str
    amount: float
    txid: str
