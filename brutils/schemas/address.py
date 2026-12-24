from typing import TypedDict


class Address(TypedDict):
    cep: str
    logradouro: str
    complemento: str
    bairro: str
    localidade: str
    uf: str
    ibge: str
    gia: str
    ddd: str
    siafi: str


class CepAddressInfo(Address, total=False):
    unidade: str
    estado: str
    regiao: str


class AddressInfo(TypedDict):
    cep: str
    state: str
    city: str
    neighborhood: str
    street: str
