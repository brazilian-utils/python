"""
brutils.legal_nature
~~~~~~~~~~~~~~~~~~~~~~~~~

Utilities for consulting and validating the official
*Natureza Jurídica* (Legal Nature) codes defined by the
Receita Federal do Brasil (RFB).

.. note::
    The codes and descriptions in this module are sourced from the
    official **Tabela de Natureza Jurídica** (RFB), as provided in the
    document used by the Cadastro Nacional (e.g., FCN).

    This module offers simple lookups and validation helpers based on
    the official table. It does not infer the current legal/registration
    status of any entity.

    Source: https://www.gov.br/empresas-e-negocios/pt-br/drei/links-e-downloads/arquivos/TABELADENATUREZAJURDICA.pdf
"""

import re
from random import choice
from typing import Dict, Optional

from brutils._internals import (
    SEPARATORS,
    _apply_mask,
    _is_code,
    _load_data,
    _only_digits,
)
from brutils.schemas.legal_nature import LegalNature

LEGAL_NATURE_LENGTH = 4
LEGAL_NATURE_REGEX = re.compile(rf"[0-9]{{3}}{SEPARATORS}[0-9]")

CATEGORIES = {
    "1": "Administração Pública",
    "2": "Entidades Empresariais",
    "3": "Entidades sem Fins Lucrativos",
    "4": "Pessoas Físicas",
    "5": "Organizações Internacionais e Outras Instituições Extraterritoriais",
}

# Codes a past revision of the table retired, with the code that replaced them
RETIRED_CODES = {
    "2076": "2070",
    "2100": None,
    "2208": "2275",
    "3042": "3069",
    "3050": None,
    "3093": "3999",
    "3123": None,
    "5002": "5010",
}

# FORMATTING
############


# Helper to normalize inputs like "101-5" => "1015"
def _normalize(code: str) -> Optional[str]:
    if not isinstance(code, str):
        return None

    digits = "".join(ch for ch in code.strip() if ch.isdigit())

    return digits if len(digits) == 4 else None


def format_legal_nature(code: str | int, pad: bool = False) -> str:
    """
    Formats a Brazilian legal nature code.

    Args:
        code (str or int): The code.
        pad (bool, optional): Whether to add the zeros missing on the left.
            Defaults to False.

    Returns:
        str: The formatted value, "" if there is nothing to format.

    Example:
        >>> format_legal_nature("2062")
        '206-2'
    """
    return _apply_mask(_only_digits(code), "000-0", pad)


def parse(code: str | int) -> str:
    """
    Removes the formatting characters of a legal nature code and returns only
    the digits.

    Args:
        code (str or int): The code.

    Returns:
        str: The value without formatting, "" if there is nothing left.

    Example:
        >>> parse("206-2")
        '2062'
    """
    return _only_digits(code)[:LEGAL_NATURE_LENGTH]


LEGAL_NATURE: Dict[str, str] = {
    # 1. ADMINISTRAÇÃO PÚBLICA
    "1015": "Órgão Público do Poder Executivo Federal",
    "1023": "Órgão Público do Poder Executivo Estadual ou do Distrito Federal",
    "1031": "Órgão Público do Poder Executivo Municipal",
    "1040": "Órgão Público do Poder Legislativo Federal",
    "1058": "Órgão Público do Poder Legislativo Estadual ou do Distrito Federal",
    "1066": "Órgão Público do Poder Legislativo Municipal",
    "1074": "Órgão Público do Poder Judiciário Federal",
    "1082": "Órgão Público do Poder Judiciário Estadual",
    "1104": "Autarquia Federal",
    "1112": "Autarquia Estadual ou do Distrito Federal",
    "1120": "Autarquia Municipal",
    "1139": "Fundação Federal",
    "1147": "Fundação Estadual ou do Distrito Federal",
    "1155": "Fundação Municipal",
    "1163": "Órgão Público Autônomo da União",
    "1171": "Órgão Público Autônomo Estadual ou do Distrito Federal",
    "1180": "Órgão Público Autônomo Municipal",
    # 2. ENTIDADES EMPRESARIAIS
    "2011": "Empresa Pública",
    "2038": "Sociedade de Economia Mista",
    "2046": "Sociedade Anônima Aberta",
    "2054": "Sociedade Anônima Fechada",
    "2062": "Sociedade Empresária Limitada",
    "2076": "Sociedade Empresária em Nome Coletivo",
    "2089": "Sociedade Empresária em Comandita Simples",
    "2097": "Sociedade Empresária em Comandita por Ações",
    "2100": "Sociedade Mercantil de Capital e Indústria (extinta pelo NCC/2002)",
    "2127": "Sociedade Empresária em Conta de Participação",
    "2135": "Empresário (Individual)",
    "2143": "Cooperativa",
    "2151": "Consórcio de Sociedades",
    "2160": "Grupo de Sociedades",
    "2178": "Estabelecimento, no Brasil, de Sociedade Estrangeira",
    "2194": "Estabelecimento, no Brasil, de Empresa Binacional Argentino-Brasileira",
    "2208": "Entidade Binacional Itaipu",
    "2216": "Empresa Domiciliada no Exterior",
    "2224": "Clube/Fundo de Investimento",
    "2232": "Sociedade Simples Pura",
    "2240": "Sociedade Simples Limitada",
    "2259": "Sociedade em Nome Coletivo",
    "2267": "Sociedade em Comandita Simples",
    "2275": "Sociedade Simples em Conta de Participação",
    "2305": "Empresa Individual de Responsabilidade Limitada",
    # 3. ENTIDADES SEM FINS LUCRATIVOS
    "3034": "Serviço Notarial e Registral (Cartório)",
    "3042": "Organização Social",
    "3050": "Organização da Sociedade Civil de Interesse Público (Oscip)",
    "3069": "Outras Formas de Fundações Mantidas com Recursos Privados",
    "3077": "Serviço Social Autônomo",
    "3085": "Condomínio Edilícios",
    "3093": "Unidade Executora (Programa Dinheiro Direto na Escola)",
    "3107": "Comissão de Conciliação Prévia",
    "3115": "Entidade de Mediação e Arbitragem",
    "3123": "Partido Político",
    "3131": "Entidade Sindical",
    "3204": "Estabelecimento, no Brasil, de Fundação ou Associação Estrangeiras",
    "3212": "Fundação ou Associação Domiciliada no Exterior",
    "3999": "Outras Formas de Associação",
    # 4. PESSOAS FÍSICAS
    "4014": "Empresa Individual Imobiliária",
    "4022": "Segurado Especial",
    "4081": "Contribuinte individual",
    # 5. ORGANIZAÇÕES INTERNACIONAIS E OUTRAS INSTITUIÇÕES EXTRATERRITORIAIS
    "5002": "Organização Internacional e Outras Instituições Extraterritoriais",
}

# The codes above keep the descriptions they always had here. The ones that are
# only in the current table (CONCLA, 2021) are added to them.
for _code, _description in _load_data("legal_nature").items():
    LEGAL_NATURE.setdefault(_code, _description)

# OPERATIONS
############


def is_valid(code: str) -> bool:
    """
    Check if a string corresponds to a valid *Natureza Jurídica* code.

    Args:
        code (str): The code to be validated. Accepts either "NNNN" or "NNN-N".

    Returns:
        bool: True if the normalized code exists in the official table, False otherwise.

    Example:
        >>> is_valid("2062")
        True
        >>> is_valid("206-2")
        True
        >>> is_valid("9999")
        False

    .. note::
        Validation is based solely on the presence of the code in the
        official RFB table. It does not verify the current legal status
        or registration of the entity.
    """
    normalized = _normalize(code)
    return normalized in LEGAL_NATURE if normalized else False


def get_description(code: str) -> Optional[str]:
    """
    Retrieve the description of a *Natureza Jurídica* code.

    Args:
        code (str): The code to look up. Accepts either "NNNN" or "NNN-N".

    Returns:
        str | None: The full description if the code is valid, otherwise None.

    Example:
        >>> get_description("2062")
        'Sociedade Empresária Limitada'
        >>> get_description("101-5")
        'Órgão Público do Poder Executivo Federal'
        >>> get_description("0000")
        None
    """
    normalized = _normalize(code)
    return LEGAL_NATURE.get(normalized) if normalized else None


def list_all() -> Dict[str, str]:
    """
    Return a copy of the full *Natureza Jurídica* table.

    Returns:
        dict[str, str]: Mapping from "NNNN" codes to descriptions.

    .. note::
       This function is deprecated and only provided for backward
       compatibility. Use `get_legal_natures` in new code.
    """
    return dict(LEGAL_NATURE)


def get_legal_natures(include_legacy: bool = False) -> dict[str, str]:
    """
    Gets every Brazilian legal nature.

    Args:
        include_legacy (bool, optional): Whether to include the codes no longer
            in force. Defaults to False.

    Returns:
        dict[str, str]: The description of each code.

    Example:
        >>> get_legal_natures()["2062"]
        'Sociedade Empresária Limitada'
        >>> len(get_legal_natures())
        92
        >>> len(get_legal_natures(include_legacy=True))
        100
    """
    return {
        code: description
        for code, description in _load_data("legal_nature").items()
        if include_legacy or code not in RETIRED_CODES
    }


def get_legal_nature(code: str | int) -> LegalNature | None:
    """
    Looks up a Brazilian legal nature code.

    A code no longer in force has "legacy" True and, in "current_code", the one
    that replaced it.

    Args:
        code (str or int): The code.

    Returns:
        LegalNature or None: The data, or None if the value is invalid or not
            found.

    Example:
        >>> get_legal_nature("206-2")
        {'code': '2062',
         'description': 'Sociedade Empresária Limitada',
         'category': {'code': '2', 'description': 'Entidades Empresariais'},
         'legacy': False}
        >>> get_legal_nature("2076")
        {'code': '2076',
         'description': 'Sociedade Empresária em Nome Coletivo',
         'category': {'code': '2', 'description': 'Entidades Empresariais'},
         'legacy': True,
         'current_code': '2070'}
    """
    if not _is_code(code) or not LEGAL_NATURE_REGEX.fullmatch(
        str(code).strip()
    ):
        return None

    digits = _only_digits(code)

    if digits not in _load_data("legal_nature"):
        return None

    legal_nature: LegalNature = {
        "code": digits,
        "description": _load_data("legal_nature")[digits],
        "category": {
            "code": digits[0],
            "description": CATEGORIES[digits[0]],
        },
        "legacy": digits in RETIRED_CODES,
    }

    if digits in RETIRED_CODES:
        legal_nature["current_code"] = RETIRED_CODES[digits]

    return legal_nature


def get_legal_natures_by_category(
    category: str | int, include_legacy: bool = False
) -> list[LegalNature]:
    """
    Gets every Brazilian legal nature of a CONCLA category.

    Args:
        category (str or int): The category, from 1 to 5.
        include_legacy (bool, optional): Whether to include the codes no longer
            in force. Defaults to False.

    Returns:
        list[LegalNature]: The list, empty if nothing is found.

    Example:
        >>> get_legal_natures_by_category(5)
        [{'code': '5010',
          'description': 'Organização Internacional',
          'category': {'code': '5',
                       'description': 'Organizações Internacionais e '
                                      'Outras Instituições '
                                      'Extraterritoriais'},
          'legacy': False},
         {'code': '5029',
          'description': 'Representação Diplomática Estrangeira',
          'category': {'code': '5',
                       'description': 'Organizações Internacionais e '
                                      'Outras Instituições '
                                      'Extraterritoriais'},
          'legacy': False},
         {'code': '5037',
          'description': 'Outras Instituições Extraterritoriais',
          'category': {'code': '5',
                       'description': 'Organizações Internacionais e '
                                      'Outras Instituições '
                                      'Extraterritoriais'},
          'legacy': False}]
    """
    if not _is_code(category) or str(category) not in CATEGORIES:
        return []

    legal_natures = [
        get_legal_nature(code)
        for code in _load_data("legal_nature")
        if code[0] == str(category)
    ]

    return [
        legal_nature
        for legal_nature in legal_natures
        if legal_nature and (include_legacy or not legal_nature["legacy"])
    ]


def generate() -> str:
    """
    Generates a random valid Brazilian legal nature code.

    Returns:
        str: A valid random value.

    Example:
        >>> generate()
        "2062"
    """
    return choice(
        [
            code
            for code in _load_data("legal_nature")
            if code not in RETIRED_CODES
        ]
    )
