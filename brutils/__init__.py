# Area Code Imports
from brutils.area_code import (
    get_area_code_by_municipality_code,
    get_area_code_info,
    get_area_codes_by_state,
)

# Bank Imports
from brutils.bank import get_bank_by_code, get_bank_by_ispb, get_banks

# Bank Account Imports
from brutils.bank_account import is_valid as is_valid_bank_account

# Boleto Imports
from brutils.boleto import format_boleto, get_boleto_info
from brutils.boleto import generate as generate_boleto
from brutils.boleto import is_valid as is_valid_boleto
from brutils.boleto import parse as parse_boleto

# CAEPF Imports
from brutils.caepf import format_caepf
from brutils.caepf import is_valid as is_valid_caepf
from brutils.caepf import parse as parse_caepf

# CBO Imports
from brutils.cbo import format_cbo, get_cbo
from brutils.cbo import is_valid as is_valid_cbo
from brutils.cbo import parse as parse_cbo

# CEI Imports
from brutils.cei import format_cei
from brutils.cei import is_valid as is_valid_cei
from brutils.cei import parse as parse_cei

# CEP Imports
from brutils.cep import (
    format_cep,
    get_address_from_cep,
    get_address_info_by_cep,
    get_cep_info_by_address,
    get_cep_information_from_address,
)
from brutils.cep import generate as generate_cep
from brutils.cep import is_valid as is_valid_cep
from brutils.cep import parse as parse_cep
from brutils.cep import remove_symbols as remove_symbols_cep

# Certidao Imports
from brutils.certidao import format_certidao, get_certidao_info
from brutils.certidao import is_valid as is_valid_certidao
from brutils.certidao import parse as parse_certidao

# CEST Imports
from brutils.cest import format_cest, get_cest
from brutils.cest import is_valid as is_valid_cest
from brutils.cest import parse as parse_cest

# CFOP Imports
from brutils.cfop import format_cfop, get_cfop
from brutils.cfop import is_valid as is_valid_cfop
from brutils.cfop import parse as parse_cfop

# CID-10 Imports
from brutils.cid10 import format_cid10, get_cid10
from brutils.cid10 import is_valid as is_valid_cid10
from brutils.cid10 import parse as parse_cid10

# Class Trib Imports
from brutils.class_trib import get_class_trib
from brutils.class_trib import is_valid as is_valid_class_trib

# CNAE Imports
from brutils.cnae import format_cnae, get_cnae
from brutils.cnae import is_valid as is_valid_cnae
from brutils.cnae import parse as parse_cnae

# CNH Imports
from brutils.cnh import format_cnh
from brutils.cnh import generate as generate_cnh
from brutils.cnh import is_valid_cnh as is_valid_cnh
from brutils.cnh import parse as parse_cnh

# CNO Imports
from brutils.cno import format_cno
from brutils.cno import is_valid as is_valid_cno
from brutils.cno import parse as parse_cno

# CNPJ Imports
from brutils.cnpj import format_cnpj, get_cnpj_info
from brutils.cnpj import generate as generate_cnpj
from brutils.cnpj import is_valid as is_valid_cnpj
from brutils.cnpj import parse as parse_cnpj
from brutils.cnpj import remove_symbols as remove_symbols_cnpj

# CNS Imports
from brutils.cns import format_cns
from brutils.cns import generate as generate_cns
from brutils.cns import is_valid as is_valid_cns
from brutils.cns import parse as parse_cns
from brutils.cns import remove_symbols as remove_symbols_cns

# CPF Imports
from brutils.cpf import format_cpf, get_cpf_info
from brutils.cpf import generate as generate_cpf
from brutils.cpf import is_valid as is_valid_cpf
from brutils.cpf import parse as parse_cpf
from brutils.cpf import remove_symbols as remove_symbols_cpf

# Credit Card Imports
from brutils.credit_card import is_valid as is_valid_credit_card

# CSOSN Imports
from brutils.csosn import is_valid as is_valid_csosn

# CST Imports
from brutils.cst import is_valid as is_valid_cst

# CST IBS/CBS Imports
from brutils.cst_ibs_cbs import get_cst_ibs_cbs
from brutils.cst_ibs_cbs import is_valid as is_valid_cst_ibs_cbs

# Currency
from brutils.currency import (
    convert_currency_to_words,
    convert_real_to_text,
    format_currency,
    parse_currency,
)

# Date Utils Import
from brutils.date_utils import (
    convert_date_to_text,
    convert_date_to_words,
    is_holiday,
)

# Email Import
from brutils.email import is_valid as is_valid_email

# GTIN Imports
from brutils.gtin import get_gtin_info
from brutils.gtin import is_valid as is_valid_gtin

# Holiday Imports
from brutils.holiday import (
    add_business_days,
    difference_in_business_days,
    get_holidays,
    is_business_day,
    sub_business_days,
)

# IBAN Imports
from brutils.iban import format_iban, get_iban_info
from brutils.iban import is_valid as is_valid_iban
from brutils.iban import parse as parse_iban

# IBGE Imports
from brutils.ibge.municipality import (
    get_code_by_municipality_name,
    get_municipalities,
    get_municipalities_by_area_code,
    get_municipality_by_code,
)
from brutils.ibge.uf import (
    convert_code_to_uf,
    convert_name_to_uf,
    convert_uf_to_name,
    get_regions,
    get_state_by_cep,
    get_state_by_ibge_code,
    get_state_capital,
    get_state_code_by_name,
    get_state_name_by_code,
    get_states,
    get_states_by_region,
    get_timezone_by_state,
)

# IE Imports
from brutils.ie import is_valid as is_valid_ie

# ISBN Imports
from brutils.isbn import format_isbn, get_isbn_info
from brutils.isbn import is_valid as is_valid_isbn
from brutils.isbn import parse as parse_isbn

# Legal Nature imports
from brutils.legal_nature import (
    format_legal_nature,
    get_legal_nature,
    get_legal_natures,
    get_legal_natures_by_category,
)
from brutils.legal_nature import generate as generate_legal_nature
from brutils.legal_nature import get_description as get_natureza_legal_nature
from brutils.legal_nature import is_valid as is_valid_legal_nature
from brutils.legal_nature import list_all as list_all_legal_nature
from brutils.legal_nature import parse as parse_legal_nature

# Legal Process Imports
from brutils.legal_process import format_legal_process, get_legal_process_info
from brutils.legal_process import generate as generate_legal_process
from brutils.legal_process import is_valid as is_valid_legal_process
from brutils.legal_process import parse as parse_legal_process
from brutils.legal_process import remove_symbols as remove_symbols_legal_process

# License Plate Imports
from brutils.license_plate import (
    convert_to_mercosul as convert_license_plate_to_mercosul,
)
from brutils.license_plate import format_license_plate
from brutils.license_plate import generate as generate_license_plate
from brutils.license_plate import get_format as get_format_license_plate
from brutils.license_plate import is_valid as is_valid_license_plate
from brutils.license_plate import parse as parse_license_plate
from brutils.license_plate import remove_symbols as remove_symbols_license_plate

# NBS Imports
from brutils.nbs import format_nbs, get_nbs
from brutils.nbs import is_valid as is_valid_nbs
from brutils.nbs import parse as parse_nbs

# NCM Imports
from brutils.ncm import format_ncm
from brutils.ncm import is_valid as is_valid_ncm
from brutils.ncm import parse as parse_ncm

# NF-e Key Imports
from brutils.nfe_key import format_nfe_key, get_nfe_key_info
from brutils.nfe_key import is_valid as is_valid_nfe_key
from brutils.nfe_key import parse as parse_nfe_key

# NFS-e Key Imports
from brutils.nfse_key import get_nfse_key_info
from brutils.nfse_key import is_valid as is_valid_nfse_key
from brutils.nfse_key import parse as parse_nfse_key

# Number Imports
from brutils.number import convert_number_to_words

# Passport Imports
from brutils.passport import format_passport
from brutils.passport import generate as generate_passport
from brutils.passport import is_valid as is_valid_passport
from brutils.passport import parse as parse_passport
from brutils.passport import remove_symbols as remove_symbols_passport

# Phone Imports
from brutils.phone import (
    format_phone,
    is_valid_landline_phone,
    is_valid_mobile_phone,
    is_valid_service_phone,
    remove_international_dialing_code,
    remove_symbols_phone,
)
from brutils.phone import generate as generate_phone
from brutils.phone import is_valid as is_valid_phone
from brutils.phone import parse as parse_phone

# PIS Imports
from brutils.pis import format_pis
from brutils.pis import generate as generate_pis
from brutils.pis import is_valid as is_valid_pis
from brutils.pis import parse as parse_pis
from brutils.pis import remove_symbols as remove_symbols_pis

# Pix Key Imports
from brutils.pix_key import get_pix_key_info
from brutils.pix_key import is_valid as is_valid_pix_key

# Pix Payload Imports
from brutils.pix_payload import generate as generate_pix_payload
from brutils.pix_payload import get_pix_payload_info
from brutils.pix_payload import is_valid as is_valid_pix_payload

# Registro Profissional Imports
from brutils.registro_profissional import (
    is_valid as is_valid_registro_profissional,
)

# RENAVAM Imports
from brutils.renavam import generate as generate_renavam
from brutils.renavam import is_valid_renavam

# Service Item Imports
from brutils.service_item import get_service_item
from brutils.service_item import is_valid as is_valid_service_item

# SUFRAMA Imports
from brutils.suframa import format_suframa
from brutils.suframa import generate as generate_suframa
from brutils.suframa import is_valid as is_valid_suframa
from brutils.suframa import parse as parse_suframa

# Text Imports
from brutils.text import capitalize, remove_accents

# VIN Imports
from brutils.vin import is_valid as is_valid_vin

# Voter ID Imports
from brutils.voter_id import format_voter_id, get_voter_id_info
from brutils.voter_id import generate as generate_voter_id
from brutils.voter_id import is_valid as is_valid_voter_id
from brutils.voter_id import parse as parse_voter_id

# Defining __all__ to expose the public methods
__all__ = [
    # CEP
    "format_cep",
    "get_address_from_cep",
    "get_cep_information_from_address",
    "get_address_info_by_cep",
    "get_cep_info_by_address",
    "generate_cep",
    "is_valid_cep",
    "remove_symbols_cep",
    "parse_cep",
    # CNPJ
    "format_cnpj",
    "generate_cnpj",
    "is_valid_cnpj",
    "remove_symbols_cnpj",
    "parse_cnpj",
    "get_cnpj_info",
    # CPF
    "format_cpf",
    "generate_cpf",
    "is_valid_cpf",
    "remove_symbols_cpf",
    "parse_cpf",
    "get_cpf_info",
    # CNH
    "is_valid_cnh",
    "format_cnh",
    "parse_cnh",
    "generate_cnh",
    # CAEPF
    "format_caepf",
    "parse_caepf",
    "is_valid_caepf",
    # CEI
    "format_cei",
    "parse_cei",
    "is_valid_cei",
    # Certidao
    "format_certidao",
    "parse_certidao",
    "is_valid_certidao",
    "get_certidao_info",
    # CNO
    "format_cno",
    "parse_cno",
    "is_valid_cno",
    # CNS
    "is_valid_cns",
    "format_cns",
    "parse_cns",
    "remove_symbols_cns",
    "generate_cns",
    # IE
    "is_valid_ie",
    # Registro Profissional
    "is_valid_registro_profissional",
    # SUFRAMA
    "format_suframa",
    "parse_suframa",
    "is_valid_suframa",
    "generate_suframa",
    # Email
    "is_valid_email",
    # Number
    "convert_number_to_words",
    # Text
    "capitalize",
    "remove_accents",
    # Legal Process
    "format_legal_process",
    "generate_legal_process",
    "is_valid_legal_process",
    "remove_symbols_legal_process",
    "parse_legal_process",
    "get_legal_process_info",
    # License Plate
    "convert_license_plate_to_mercosul",
    "format_license_plate",
    "generate_license_plate",
    "get_format_license_plate",
    "is_valid_license_plate",
    "remove_symbols_license_plate",
    "parse_license_plate",
    # GTIN
    "is_valid_gtin",
    "get_gtin_info",
    # ISBN
    "format_isbn",
    "parse_isbn",
    "is_valid_isbn",
    "get_isbn_info",
    # VIN
    "is_valid_vin",
    # Phone
    "format_phone",
    "remove_international_dialing_code",
    "remove_symbols_phone",
    "generate_phone",
    "is_valid_phone",
    "parse_phone",
    "is_valid_landline_phone",
    "is_valid_mobile_phone",
    "is_valid_service_phone",
    # Pix Key
    "is_valid_pix_key",
    "get_pix_key_info",
    # Pix Payload
    "generate_pix_payload",
    "is_valid_pix_payload",
    "get_pix_payload_info",
    # PIS
    "format_pis",
    "generate_pis",
    "is_valid_pis",
    "remove_symbols_pis",
    "parse_pis",
    # RENAVAM
    "is_valid_renavam",
    "generate_renavam",
    # Class Trib
    "is_valid_class_trib",
    "get_class_trib",
    # CSOSN
    "is_valid_csosn",
    # CST
    "is_valid_cst",
    # CST IBS/CBS
    "is_valid_cst_ibs_cbs",
    "get_cst_ibs_cbs",
    # NF-e Key
    "format_nfe_key",
    "parse_nfe_key",
    "is_valid_nfe_key",
    "get_nfe_key_info",
    # NFS-e Key
    "parse_nfse_key",
    "is_valid_nfse_key",
    "get_nfse_key_info",
    # Voter ID
    "format_voter_id",
    "generate_voter_id",
    "is_valid_voter_id",
    "parse_voter_id",
    "get_voter_id_info",
    # IBGE
    "convert_code_to_uf",
    "convert_name_to_uf",
    "convert_uf_to_name",
    "get_code_by_municipality_name",
    "get_municipality_by_code",
    "get_municipalities",
    "get_municipalities_by_area_code",
    "get_states",
    "get_states_by_region",
    "get_state_by_ibge_code",
    "get_state_code_by_name",
    "get_state_name_by_code",
    "get_state_by_cep",
    "get_state_capital",
    "get_timezone_by_state",
    "get_regions",
    # Area Code
    "get_area_code_info",
    "get_area_codes_by_state",
    "get_area_code_by_municipality_code",
    # Date Utils
    "is_holiday",
    "convert_date_to_text",
    "convert_date_to_words",
    # Holiday
    "get_holidays",
    "is_business_day",
    "add_business_days",
    "sub_business_days",
    "difference_in_business_days",
    # Currency
    "format_currency",
    "convert_real_to_text",
    "convert_currency_to_words",
    "parse_currency",
    # Boleto
    "format_boleto",
    "parse_boleto",
    "is_valid_boleto",
    "get_boleto_info",
    "generate_boleto",
    # Bank
    "get_banks",
    "get_bank_by_code",
    "get_bank_by_ispb",
    # Bank Account
    "is_valid_bank_account",
    # Credit Card
    "is_valid_credit_card",
    # IBAN
    "format_iban",
    "parse_iban",
    "is_valid_iban",
    "get_iban_info",
    # Legal Nature
    "is_valid_legal_nature",
    "get_natureza_legal_nature",
    "list_all_legal_nature",
    "get_legal_natures",
    "format_legal_nature",
    "parse_legal_nature",
    "get_legal_nature",
    "get_legal_natures_by_category",
    "generate_legal_nature",
    # CBO
    "format_cbo",
    "parse_cbo",
    "is_valid_cbo",
    "get_cbo",
    # CEST
    "format_cest",
    "parse_cest",
    "is_valid_cest",
    "get_cest",
    # CFOP
    "format_cfop",
    "parse_cfop",
    "is_valid_cfop",
    "get_cfop",
    # CID-10
    "format_cid10",
    "parse_cid10",
    "is_valid_cid10",
    "get_cid10",
    # CNAE
    "format_cnae",
    "parse_cnae",
    "is_valid_cnae",
    "get_cnae",
    # NBS
    "format_nbs",
    "parse_nbs",
    "is_valid_nbs",
    "get_nbs",
    # NCM
    "format_ncm",
    "parse_ncm",
    "is_valid_ncm",
    # Service Item
    "is_valid_service_item",
    "get_service_item",
    # Passport
    "is_valid_passport",
    "remove_symbols_passport",
    "format_passport",
    "generate_passport",
    "parse_passport",
]
