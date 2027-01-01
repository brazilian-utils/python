![Brazilian Utils Logo](https://github.com/brazilian-utils/brand/raw/main/github-hero/github-hero-python.png)

<div align="center">
<p>Utils library for Brazilian-specific businesses.</p>

[![GitHub License](https://img.shields.io/github/license/brazilian-utils/python?color=blue)](https://opensource.org/license/mit)
[![Package version](https://shields.io/pypi/v/brutils)](https://pypi.org/project/brutils/)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/brutils)](https://pypi.org/project/brutils/)
[![PyPI - Status](https://img.shields.io/pypi/status/brutils)](https://pypi.org/project/brutils/)
[![Downloads per Month](https://shields.io/pypi/dm/brutils)](https://pypistats.org/packages/brutils)

[![run-tests](https://github.com/brazilian-utils/python/actions/workflows/run-tests.yml/badge.svg)](https://github.com/brazilian-utils/python/actions/workflows/run-tests.yml)
[![check-lint](https://github.com/brazilian-utils/python/actions/workflows/check-lint.yml/badge.svg)](https://github.com/brazilian-utils/python/actions/workflows/check-lint.yml)
[![codecov](https://codecov.io/gh/brazilian-utils/python/branch/main/graph/badge.svg)](https://codecov.io/gh/brazilian-utils/python)

### [Procurando pela versão em português?](README.md)

</div>

# Getting Started

Brazilian Utils is a library focused on solving problems that we face daily in
the development of applications for the Brazilian business.

- [Installation](#installation)
- [Usage](#usage)
- [Utilities](#utilities)
- [Feature Request and Bug Report](#feature-request-and-bug-report)
- [Questions? Ideas?](#questions-ideas)
- [Code Contribution](#code-contribution)

# Installation

```bash
pip install brutils
```

# Usage

To use one of our utilities you just need to import the required function as in the example below:

```python
>>> from brutils import is_valid_cpf
>>> is_valid_cpf('00011122233')
False
```

# Utilities
- [CPF](#cpf)
  - [is\_valid\_cpf](#is_valid_cpf)
  - [format\_cpf](#format_cpf)
  - [remove\_symbols\_cpf](#remove_symbols_cpf)
  - [generate\_cpf](#generate_cpf)
  - [parse_cpf](#parse_cpf)
  - [get_cpf_info](#get_cpf_info)
- [CNPJ](#cnpj)
  - [is\_valid\_cnpj](#is_valid_cnpj)
  - [format\_cnpj](#format_cnpj)
  - [remove\_symbols\_cnpj](#remove_symbols_cnpj)
  - [generate\_cnpj](#generate_cnpj)
  - [parse_cnpj](#parse_cnpj)
  - [get_cnpj_info](#get_cnpj_info)
- [CEP](#cep)
  - [is\_valid\_cep](#is_valid_cep)
  - [format\_cep](#format_cep)
  - [remove\_symbols\_cep](#remove_symbols_cep)
  - [generate\_cep](#generate_cep)
  - [get\_address\_from\_cep](#get_address_from_cep)
  - [get\_cep\_information\_from\_address](#get_cep_information_from_address)
  - [parse_cep](#parse_cep)
  - [get_address_info_by_cep](#get_address_info_by_cep)
  - [get_cep_info_by_address](#get_cep_info_by_address)
- [Date](#date)
  - [convert\_date\_to_text](#convert_date_to_text)
  - [convert_date_to_words](#convert_date_to_words)
- [Phone](#phone)
  - [is\_valid\_phone](#is_valid_phone)
  - [format\_phone](#format_phone)
  - [remove\_symbols\_phone](#remove_symbols_phone)
  - [remove\_international\_dialing\_code](#remove_international_dialing_code)
  - [generate\_phone](#generate_phone)
  - [parse_phone](#parse_phone)
  - [is_valid_landline_phone](#is_valid_landline_phone)
  - [is_valid_mobile_phone](#is_valid_mobile_phone)
  - [is_valid_service_phone](#is_valid_service_phone)
- [Pix Key](#pix-key)
  - [is_valid_pix_key](#is_valid_pix_key)
  - [get_pix_key_info](#get_pix_key_info)
- [Pix Payload](#pix-payload)
  - [generate_pix_payload](#generate_pix_payload)
  - [is_valid_pix_payload](#is_valid_pix_payload)
  - [get_pix_payload_info](#get_pix_payload_info)
- [Email](#email)
  - [is\_valid\_email](#is_valid_email)
- [Number](#number)
  - [convert_number_to_words](#convert_number_to_words)
- [Text](#text)
  - [capitalize](#capitalize)
  - [remove_accents](#remove_accents)
- [CNH](#cnh)
  - [is\_valid\_cnh](#is_valid_cnh)
  - [format_cnh](#format_cnh)
  - [parse_cnh](#parse_cnh)
  - [generate_cnh](#generate_cnh)
- [CAEPF](#caepf)
  - [format_caepf](#format_caepf)
  - [parse_caepf](#parse_caepf)
  - [is_valid_caepf](#is_valid_caepf)
- [CEI](#cei)
  - [format_cei](#format_cei)
  - [parse_cei](#parse_cei)
  - [is_valid_cei](#is_valid_cei)
- [Civil Registry Certificate](#civil-registry-certificate)
  - [format_certidao](#format_certidao)
  - [parse_certidao](#parse_certidao)
  - [is_valid_certidao](#is_valid_certidao)
  - [get_certidao_info](#get_certidao_info)
- [CNO](#cno)
  - [format_cno](#format_cno)
  - [parse_cno](#parse_cno)
  - [is_valid_cno](#is_valid_cno)
- [CNS](#cns)
  - [is_valid_cns](#is_valid_cns)
  - [format_cns](#format_cns)
  - [parse_cns](#parse_cns)
  - [remove_symbols_cns](#remove_symbols_cns)
  - [generate_cns](#generate_cns)
- [State Tax Registration](#state-tax-registration)
  - [is_valid_ie](#is_valid_ie)
- [Professional Registration](#professional-registration)
  - [is_valid_registro_profissional](#is_valid_registro_profissional)
- [SUFRAMA](#suframa)
  - [format_suframa](#format_suframa)
  - [parse_suframa](#parse_suframa)
  - [is_valid_suframa](#is_valid_suframa)
  - [generate_suframa](#generate_suframa)
- [License Plate](#license-plate)
  - [is\_valid\_license\_plate](#is_valid_license_plate)
  - [format\_license\_plate](#format_license_plate)
  - [remove\_symbols\_license\_plate](#remove_symbols_license_plate)
  - [generate\_license\_plate](#generate_license_plate)
  - [convert\_license\_plate\_to\_mercosul](#convert_license_plate_to_mercosul)
  - [get\_format\_license\_plate](#get_format_license_plate)
  - [parse_license_plate](#parse_license_plate)
- [GTIN](#gtin)
  - [is_valid_gtin](#is_valid_gtin)
  - [get_gtin_info](#get_gtin_info)
- [ISBN](#isbn)
  - [format_isbn](#format_isbn)
  - [parse_isbn](#parse_isbn)
  - [is_valid_isbn](#is_valid_isbn)
  - [get_isbn_info](#get_isbn_info)
- [VIN](#vin)
  - [is_valid_vin](#is_valid_vin)
- [PIS](#pis)
  - [is\_valid\_pis](#is_valid_pis)
  - [format\_pis](#format_pis)
  - [remove\_symbols\_pis](#remove_symbols_pis)
  - [generate\_pis](#generate_pis)
  - [parse_pis](#parse_pis)
- [RENAVAM](#renavam)
  - [is_valid_renavam](#is_valid_renavam)
  - [generate_renavam](#generate_renavam)
- [cClassTrib](#cclasstrib)
  - [is_valid_class_trib](#is_valid_class_trib)
  - [get_class_trib](#get_class_trib)
- [CSOSN](#csosn)
  - [is_valid_csosn](#is_valid_csosn)
- [CST](#cst)
  - [is_valid_cst](#is_valid_cst)
- [CST IBS/CBS](#cst-ibscbs)
  - [is_valid_cst_ibs_cbs](#is_valid_cst_ibs_cbs)
  - [get_cst_ibs_cbs](#get_cst_ibs_cbs)
- [NF-e Access Key](#nf-e-access-key)
  - [format_nfe_key](#format_nfe_key)
  - [parse_nfe_key](#parse_nfe_key)
  - [is_valid_nfe_key](#is_valid_nfe_key)
  - [get_nfe_key_info](#get_nfe_key_info)
- [NFS-e Access Key](#nfs-e-access-key)
  - [parse_nfse_key](#parse_nfse_key)
  - [is_valid_nfse_key](#is_valid_nfse_key)
  - [get_nfse_key_info](#get_nfse_key_info)
- [Legal Process](#legal-process)
  - [is\_valid\_legal\_process](#is_valid_legal_process)
  - [format\_legal\_process](#format_legal_process)
  - [remove\_symbols\_legal\_process](#remove_symbols_legal_process)
  - [generate\_legal\_process](#generate_legal_process)
  - [parse_legal_process](#parse_legal_process)
  - [get_legal_process_info](#get_legal_process_info)
- [Voter ID](#voter-id)
  - [is_valid_voter_id](#is_valid_voter_id)
  - [format_voter_id](#format_voter_id)
  - [generate_voter_id](#generate_voter_id)
  - [parse_voter_id](#parse_voter_id)
  - [get_voter_id_info](#get_voter_id_info)
- [IBGE](#ibge)
  - [convert_code_to_uf](#convert_code_to_uf)
  - [convert_uf_to_name](#convert_uf_to_name)
  - [convert_name_to_uf](#convert_name_to_uf)
  - [get_code_by_municipality_name](#get_code_by_municipality_name)
  - [get\_municipality\_by\_code](#get_municipality_by_code)
  - [get_municipalities](#get_municipalities)
  - [get_municipalities_by_area_code](#get_municipalities_by_area_code)
  - [get_states](#get_states)
  - [get_states_by_region](#get_states_by_region)
  - [get_state_by_ibge_code](#get_state_by_ibge_code)
  - [get_state_by_cep](#get_state_by_cep)
  - [get_state_capital](#get_state_capital)
  - [get_timezone_by_state](#get_timezone_by_state)
  - [get_regions](#get_regions)
  - [get_state_code_by_name](#get_state_code_by_name)
  - [get_state_name_by_code](#get_state_name_by_code)
- [Area Code](#area-code)
  - [get_area_code_info](#get_area_code_info)
  - [get_area_codes_by_state](#get_area_codes_by_state)
  - [get_area_code_by_municipality_code](#get_area_code_by_municipality_code)
- [Holidays](#holidays)
  - [is_holiday](#is_holiday)
  - [get_holidays](#get_holidays)
  - [is_business_day](#is_business_day)
  - [add_business_days](#add_business_days)
  - [sub_business_days](#sub_business_days)
  - [difference_in_business_days](#difference_in_business_days)
- [Monetary](#monetary)
  - [format_currency](#format_currency)
  - [convert\_real\_to\_text](#convert_real_to_text)
  - [parse_currency](#parse_currency)
  - [convert_currency_to_words](#convert_currency_to_words)
- [Boleto](#boleto)
  - [format_boleto](#format_boleto)
  - [parse_boleto](#parse_boleto)
  - [is_valid_boleto](#is_valid_boleto)
  - [get_boleto_info](#get_boleto_info)
  - [generate_boleto](#generate_boleto)
- [Bank](#bank)
  - [get_banks](#get_banks)
  - [get_bank_by_code](#get_bank_by_code)
  - [get_bank_by_ispb](#get_bank_by_ispb)
- [Bank Account](#bank-account)
  - [is_valid_bank_account](#is_valid_bank_account)
- [Credit Card](#credit-card)
  - [is_valid_credit_card](#is_valid_credit_card)
- [IBAN](#iban)
  - [format_iban](#format_iban)
  - [parse_iban](#parse_iban)
  - [is_valid_iban](#is_valid_iban)
  - [get_iban_info](#get_iban_info)
- [Legal Nature](#legal-nature)
  - [is_valid_legal_nature](#is_valid_legal_nature)
  - [get_legal_nature_description](#get_legal_nature_description)
  - [list_all_legal_nature](#list_all_legal_nature)
  - [format_legal_nature](#format_legal_nature)
  - [parse_legal_nature](#parse_legal_nature)
  - [get_legal_nature](#get_legal_nature)
  - [get_legal_natures_by_category](#get_legal_natures_by_category)
  - [generate_legal_nature](#generate_legal_nature)
  - [get_legal_natures](#get_legal_natures)
- [CBO](#cbo)
  - [format_cbo](#format_cbo)
  - [parse_cbo](#parse_cbo)
  - [is_valid_cbo](#is_valid_cbo)
  - [get_cbo](#get_cbo)
- [CEST](#cest)
  - [format_cest](#format_cest)
  - [parse_cest](#parse_cest)
  - [is_valid_cest](#is_valid_cest)
  - [get_cest](#get_cest)
- [CFOP](#cfop)
  - [format_cfop](#format_cfop)
  - [parse_cfop](#parse_cfop)
  - [is_valid_cfop](#is_valid_cfop)
  - [get_cfop](#get_cfop)
- [CID-10](#cid-10)
  - [format_cid10](#format_cid10)
  - [parse_cid10](#parse_cid10)
  - [is_valid_cid10](#is_valid_cid10)
  - [get_cid10](#get_cid10)
- [CNAE](#cnae)
  - [format_cnae](#format_cnae)
  - [parse_cnae](#parse_cnae)
  - [is_valid_cnae](#is_valid_cnae)
  - [get_cnae](#get_cnae)
- [NBS](#nbs)
  - [format_nbs](#format_nbs)
  - [parse_nbs](#parse_nbs)
  - [is_valid_nbs](#is_valid_nbs)
  - [get_nbs](#get_nbs)
- [NCM](#ncm)
  - [format_ncm](#format_ncm)
  - [parse_ncm](#parse_ncm)
  - [is_valid_ncm](#is_valid_ncm)
- [Service List](#service-list)
  - [is_valid_service_item](#is_valid_service_item)
  - [get_service_item](#get_service_item)
- [Passport](#passport)
  - [is_valid_passport](#is_valid_passport)
  - [format_passport](#format_passport)
  - [remove_symbols_passport](#remove_symbols_passport)
  - [generate_passport](#generate_passport)
  - [parse_passport](#parse_passport)

## CPF

### is_valid_cpf

Returns whether or not the verifying checksum digits of the given CPF
(Brazilian Individual Taxpayer Number) match its base number.
This function does not verify the existence of the CPF; it only
validates the format of the string.

Args:

- cpf (str): The CPF to be validated, a 11-digit string

Returns:

- bool: True if the checksum digits match the base number,
          False otherwise.

Example:

```python
>>> from brutils import is_valid_cpf
>>> is_valid_cpf("82178537464")
True
>>> is_valid_cpf('00011122233')
False
```

### format_cpf

Format a CPF (Brazilian Individual Taxpayer Number) for display with visual
aid symbols. This function takes a numbers-only CPF string as input and adds
standard formatting visual aid symbols for display.

Args:

- cpf (str): A numbers-only CPF string.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.
- obfuscate (bool, optional): Whether to hide digits with "*". Defaults to
  False.

Returns:

- str: A formatted CPF string with standard visual aid symbols or
         None if the input is invalid.

Example:

```python
>>> from brutils import format_cpf
>>> format_cpf('82178537464')
'821.785.374-64'
>>> format_cpf("55550207753")
'555.502.077-53'
```

### remove_symbols_cpf

Removes specific symbols from a CPF (Brazilian Individual Taxpayer Number)
string. This function takes a CPF string as input and removes all occurrences of
the '.', '-' characters from it.

Args:

- cpf (str): The CPF string containing symbols to be removed.

Returns:

- str: A new string with the specified symbols removed.

Example:

```python
>>> from brutils import remove_symbols_cpf
>>> remove_symbols_cpf('000.111.222-33')
'00011122233'
```

### generate_cpf

Generate a random valid CPF (Brazilian Individual Taxpayer Number) digit string.

Args:

- uf (str, optional): The two-letter code of the state of the CPF. Any state by
  default.

Returns:

- str: A random valid CPF string.

Example:

```python
>>> from brutils import generate_cpf
>>> generate_cpf()
'17433964657'
>>> generate_cpf()
"10895948109"
```

### parse_cpf

Removes the formatting characters of a CPF and returns only the digits.

Args:

- cpf (str or int): The CPF.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cpf
>>> parse_cpf("821.785.374-64")
'82178537464'
```

### get_cpf_info

Reads the fields of a CPF, including its fiscal region.

Args:

- cpf (str): The CPF.

Returns:

- CpfInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_cpf_info
>>> get_cpf_info("821.785.374-64")
{'base': '82178537',
 'fiscal_region': '4',
 'states': ['AL', 'PB', 'PE', 'RN'],
 'check_digits': '64'}
```

## CNPJ

### is_valid_cnpj

Returns whether or not the verifying checksum digits of the given CNPJ
(Brazilian Company Registration Number) match its base number.
Input should be a 14-character string, allowing digits and uppercase letters
in the first 12 positions and digits in the last 2 positions. This function
does not verify the existence of the CNPJ; it only validates the format of the
string.

Args:

- cnpj (str): The CNPJ to be validated.
- version (int, optional): 1 to accept only the numeric CNPJ, 2 to accept the
  alphanumeric one too. With it, spaces, dots, hyphens and slashes between the
  groups are accepted.

Returns:

- bool: True if the checksum digits match the base number,
          False otherwise.

Example:

```python
>>> from brutils import is_valid_cnpj
>>> is_valid_cnpj('03560714000142')
True
>>> is_valid_cnpj('00111222000133')
False
>>> is_valid_cnpj('12.ABC.345/01DE-35', version=2)
True
```

### format_cnpj

Formats a CNPJ (Brazilian Company Registration Number) string for visual
display.
This function takes a CNPJ string as input, validates its format, and
formats it with standard visual aid symbols for display purposes.

Args:

- cnpj (str): The CNPJ string to be formatted for display.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.
- obfuscate (bool, optional): Whether to hide digits with "*". Defaults to
  False.

Returns:

- str: The formatted CNPJ with visual aid symbols if it's valid,
         None if it's not valid.

Example:

```python
>>> from brutils import format_cnpj
>>> format_cnpj("03560714000142")
'03.560.714/0001-42'
>>> format_cnpj("98765432100100")
None
```

### remove_symbols_cnpj

Removes specific symbols from a CNPJ (Brazilian Company Registration Number)
string.
This function takes a CNPJ string as input and removes all occurrences of
the '.', '/' and '-' characters from it.

Args:

- cnpj (str): The CNPJ string containing symbols to be removed.

Returns:

- str: A new string with the specified symbols removed.

Example:

```python
>>> from brutils import remove_symbols_cnpj
>>> remove_symbols_cnpj('00.111.222/0001-00')
'00111222000100'
```

### generate_cnpj

Generates a random valid CNPJ (Brazilian Company Registration Number) string.
An optional branch number parameter can be given; it defaults to 1. Use
`alphanumeric=True` to generate a CNPJ whose first 12 positions may contain
digits and uppercase letters.

Args:

- branch (int | str): An optional branch number to be included in the CNPJ.
  Alphanumeric branch values are accepted only with `alphanumeric=True`.
- alphanumeric (bool): Whether the generated CNPJ should be alphanumeric.

Returns:

- str: A randomly generated valid CNPJ string.

Example:

```python
>>> from brutils import generate_cnpj
>>> generate_cnpj()
'34665388000161'
>>> generate_cnpj(1234)
"01745284123455"
>>> generate_cnpj(alphanumeric=True)
"9359QAG9000184"
>>> generate_cnpj(branch="AB12", alphanumeric=True)
"BR2026UTAB1290"
>>> generate_cnpj(branch="CD34", alphanumeric=True)
# Invalid CNPJ for validation examples:
"NX9K79E2CD3400"
```

### parse_cnpj

Removes the CNPJ formatting characters and returns the digits, or the letters
and digits in upper case (version 2).

Args:

- cnpj (str or int): The CNPJ.
- version (int, optional): 1 (default) for the numeric CNPJ, 2 to accept the
  alphanumeric one too.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cnpj
>>> parse_cnpj("03.560.714/0001-42")
'03560714000142'
>>> parse_cnpj("12.abc.345/01de-35", version=2)
'12ABC34501DE35'
```

### get_cnpj_info

Reads the root, branch and check digits of a CNPJ.

Args:

- cnpj (str): The CNPJ.
- version (int, optional): 1 (default) for the numeric CNPJ, 2 to accept the
  alphanumeric one too.

Returns:

- CnpjInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_cnpj_info
>>> get_cnpj_info("03.560.714/0001-42")
{'root': '03560714',
 'branch': '0001',
 'check_digits': '42',
 'is_initial_headquarters': True}
```

## CEP

### is_valid_cep

Checks if a Brazilian CEP (Postal Code) is valid.
To be considered valid, the input must be a string containing exactly 8 digits.
This function does not verify if the CEP is a real postal code; it only
validates the format of the string.

Args:

- cep (str): The string containing the CEP to be checked.

Returns:

- bool: True if the CEP is valid (8 digits), False otherwise.

Example:

```python
>>> from brutils import is_valid_cep
>>> is_valid_cep('01310200')
True
>>> is_valid_cep("12345")
False
>>> is_valid_cep("abcdefgh")
False
```

### format_cep

This function takes a CEP (Postal Code) as input and, if it is a valid
8-digit CEP, formats it into the standard "12345-678" format.

Args:

- cep (str): The input CEP (Postal Code) to be formatted.
- pad (bool, optional): Whether to add the zeros missing on the left. The CEP is
  not validated then. Defaults to False.

Returns:

- str: The formatted CEP in the "12345-678" format if it's valid,
         None if it's not valid.

Example:

```python
>>> from brutils import format_cep
>>> format_cep('01310200')
'01310-200'
>>> format_cep("12345678")
"12345-678"
>>> format_cep("12345")
None
>>> format_cep(1310200, pad=True)
'01310-200'
```

### remove_symbols_cep

This function takes a CEP (Postal Code) as input and removes all occurrences of
the '.' and '-' characters from it.

Args:

- cep (str): The input CEP (Postal Code) containing symbols to be removed.

Returns:

- str: A new string with the specified symbols removed.

Example:

```python
>>> from brutils import remove_symbols_cep
>>> remove_symbols_cep('01310-200')
'01310200'
>>> remove_symbols_cep("123-45.678.9")
"123456789"
>>> remove_symbols_cep("abc.xyz")
"abcxyz"
```

### generate_cep

Generates a random 8-digit CEP (Postal Code) number as a string.

Returns:

- str: A randomly generated 8-digit number.

Example:

```python
>>> from brutils import generate_cep
>>> generate_cep()
'77520503'
```

### get_address_from_cep

> **Deprecated**: it still works, but use
> [get_address_info_by_cep](#get_address_info_by_cep) in new code.

Fetches address information from a given CEP (Postal Code) using the ViaCEP API.

Args:

- cep (str): The CEP (Postal Code) to be used in the search.
- raise_exceptions (bool, optional): Whether to raise exceptions when the CEP is invalid or not found. Defaults to False.

Returns:

- Address | None: An Address object (TypedDict) containing the address information if the CEP is found, None otherwise.

Example:

```python
>>> from brutils import get_address_from_cep
>>> get_address_from_cep("12345678")
{
    "cep": "12345-678",
    "logradouro": "Rua Example",
    "complemento": "",
    "bairro": "Example",
    "localidade": "Example",
    "uf": "EX",
    "ibge": "1234567",
    "gia": "1234",
    "ddd": "12",
    "siafi": "1234"
}
```

### get_cep_information_from_address

> **Deprecated**: it still works, but use
> [get_cep_info_by_address](#get_cep_info_by_address) in new code.

Fetches CEP (Postal Code) options from a given address using the ViaCEP API.

Args:

- federal_unit (str): The two-letter abbreviation of the Brazilian state.
- city (str): The name of the city.
- street (str): The name (or substring) of the street.
- raise_exceptions (bool, optional): Whether to raise exceptions when the address is invalid or not found. Defaults to False.

Returns:

- list[Address] | None: A list of Address objects (TypedDict) containing the address information if the address is found, None otherwise.

Example:

```python
>>> from brutils import get_cep_information_from_address
>>> get_cep_information_from_address("EX", "Example", "Rua Example")
[
    {
        "cep": "12345-678",
        "logradouro": "Rua Example",
        "complemento": "",
        "bairro": "Example",
        "localidade": "Example",
        "uf": "EX",
        "ibge": "1234567",
        "gia": "1234",
        "ddd": "12",
        "siafi": "1234"
    }
]
```

### parse_cep

Removes the formatting characters of a CEP and returns only the digits.

Args:

- cep (str or int): The CEP.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cep
>>> parse_cep("01310-200")
'01310200'
```

### get_address_info_by_cep

Fetches the address of a CEP from several services at the same time and returns
the first answer. It uses the network.

Args:

- cep (str or int): The CEP, with or without symbols.
- providers (list[str], optional): The services to ask: "viacep", "widenet" and
  "brasilapi". Defaults to ViaCEP and BrasilAPI.
- timeout_ms (int or float, optional): The maximum time to wait, in
  milliseconds. By default there is no limit.

Returns:

- AddressInfo: The address, with the CEP in digits.

Raises:

- InvalidCEP: If the CEP does not have 8 digits.
- ValueError: If there is no known service in the list or the time is not a
  positive number.
- CEPNotFound: If the CEP does not exist.
- CEPServiceError: If every service failed or the time ran out.

Example:

```python
>>> from brutils import get_address_info_by_cep
>>> get_address_info_by_cep("01310-100")
{'cep': '01310100',
 'state': 'SP',
 'city': 'São Paulo',
 'neighborhood': 'Bela Vista',
 'street': 'Avenida Paulista'}
```

### get_cep_info_by_address

Looks up every CEP of a street in ViaCEP. It uses the network.

Args:

- federal_unit (str): The code of the state.
- city (str): The name of the city, with at least 3 characters.
- street (str): The name of the street, or part of it, with at least 3
  characters.

Returns:

- list[CepAddressInfo]: The records as ViaCEP returns them.

Raises:

- ValueError: If the state, the city or the street is invalid.
- CEPNotFound: If there is no CEP for the address.
- CEPServiceError: If ViaCEP answers with an error.
- URLError: If the connection fails.

Example:

```python
>>> from brutils import get_cep_info_by_address
>>> addresses = get_cep_info_by_address(
...     "SP", "São Paulo", "Avenida Paulista"
... )
>>> addresses[0]["cep"]
'01311-000'
```

## Date

### convert_date_to_text

> **Deprecated**: it still works, but use
> [convert_date_to_words](#convert_date_to_words) in new code.

Convert a brazilian date (dd/mm/yyyy) format in their portuguese textual representation.

Args:
 - date (str): A date in a string format dd/mm/yyyy.

Return:
 - (str) | None: A portuguese textual representation of the date or None case a date is invalid.


Example:

````python
>>> from brutils import convert_date_to_text
>>> convert_date_to_text("25/12/2000")
"Vinte e cinco de dezembro de dois mil"
>>> convert_date_to_text("31/02/2000")
None
>>> convert_date_to_text("29/02/2024")
"Vinte e nove de fevereiro de dois mil e vinte e quatro"
>>> convert_date_to_text("1/08/2024")
"Primeiro de agosto de dois mil e vinte e quatro"
````

### convert_date_to_words

Writes a date in words.

Args:

- date (date or str): The date. A string has the format "dd/mm/yyyy" or
  "yyyy-mm-dd".
- style (str, optional): "full" (default) writes everything in words, "month"
  only the month.
- weekday (bool, optional): Whether to start with the day of the week. Defaults
  to False.

Returns:

- str: The date in lowercase words, "" if it is invalid.

Example:

```python
>>> from brutils import convert_date_to_words
>>> convert_date_to_words("01/03/2024")
'primeiro de março de dois mil e vinte e quatro'
>>> convert_date_to_words("2024-03-01", style="month")
'1º de março de 2024'
>>> convert_date_to_words("01/03/2024", style="month", weekday=True)
'sexta-feira, 1º de março de 2024'
```

## Phone

### is_valid_phone

Return whether a Brazilian phone number is valid.
It does not verify if the number actually exists.

```
is_valid_phone(phone_number, type)
```

Args:

- phone_number:
  - the phone number to be validated
  - digits only, no symbols
  - without the country code
  - should include the area code (DDD) with two digits
  - example: '+55 48 9999 9999' should be used as '4899999999'
  - mandatory

- type:
  - 'mobile' to validate only mobile numbers
  - 'landline' to validate only landline phone numbers
  - if not specified, it validates for either.
  - optional

- accept (list[str]):
  - the types to accept: 'mobile', 'landline' and 'service' (0800, 4004, 190...)
  - it replaces the type parameter
  - optional

- version (int):
  - 1, or 2 to refuse the satellite numbers, which start with 700
  - with accept or version, symbols and the country code are accepted, and the
    area code must exist
  - optional

Returns:

- bool: True if the phone number is valid. False otherwise.

Example:

```python
>>> from brutils import is_valid_phone
>>> is_valid_phone('11994029275')
True
>>> is_valid_phone('11994029275', 'mobile')
True
>>> is_valid_phone('1938814933', 'landline')
True
>>> is_valid_phone('08001234567', accept=['service'])
True
```

### format_phone

Format a phone number for visual display. This function takes a string representing a phone number containing only numbers as input and adds standard formatting symbols for display.

Args:

- phone (str or int): The phone number.
- mask (str, optional): "sn" for the number without the DDD, "nanp" for the DDD
  in parentheses, "international", "e164", "service" (0800, 4004, 190...) or
  "auto", which chooses one by the value. With it, an incomplete value is
  formatted as far as it goes, and the number is not validated.
- obfuscate (bool, optional): Whether to hide digits with "*". Defaults to
  False. The mask is "sn" if none is given.

Returns:

- str: The formatted phone number for display or None if it is not valid and neither mask nor obfuscate is given.

Example:

```python
>>> from brutils import format_phone
>>> format_phone("11994029275")
'(11)99402-9275'
>>> format_phone("1635014415")
'(16)3501-4415'
>>> format_phone("333333")
None
>>> format_phone("11994029275", mask="nanp")
'(11) 99402-9275'
>>> format_phone("11994029275", mask="nanp", obfuscate=True)
'(11) *****-**75'
```

### remove_symbols_phone

Remove symbols from the phone number. This function takes a phone number as input and removes all symbols, such as parentheses '()', dashes '-', and spaces ' '.

Args:

- phone (str): The input phone number containing the symbols to be removed.

Returns:

- str: A new string with the specified symbols removed.

Example:

```python
>>> from brutils import remove_symbols_phone
>>> remove_symbols_phone('(21)2569-6969')
'2125696969'
>>> remove_symbols_phone('11 9999-8888')
'1199998888'
>>> remove_symbols_phone('333333')
'333333'
```

### remove_international_dialing_code

Remove the international code (+55) from a string containing a Brazilian phone number, preserving other special characters.

Args:

- phone (str): The input phone number that may contain the international code.

Returns:

- str: A new string without the international code, preserving other special characters.

Example:

```python
>>> from brutils import remove_international_dialing_code
>>> remove_international_dialing_code("5521994029275")
"21994029275"
>>> remove_international_dialing_code("+5521994029275")
"+21994029275"
>>> remove_international_dialing_code("5555994029275")
"55994029275"
>>> remove_international_dialing_code("21994029275")
"21994029275"
>>> remove_international_dialing_code("(+55)21994029275")
"(+)21994029275"
```

### generate_phone

Generates a valid random phone number.

Args:

- type (str): It can be "landline", "mobile" or "service".
                If not specified, the function generates
                a random landline or mobile number.

Returns:

- str: A randomly generated valid phone number.

Example:

```python
>>> from brutils import generate_phone
>>> generate_phone()
"5929797740"
>>> generate_phone("mobile")
"1899115895"
>>> generate_phone("landline")
"5535317900"
```

### parse_phone

Removes the formatting characters of a phone number and returns only the
digits, up to 11.

The country code is removed too.

Args:

- phone (str or int): The phone number.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_phone
>>> parse_phone("+55 (11) 98888-7777")
'11988887777'
```

### is_valid_landline_phone

Checks whether a phone number is a valid Brazilian landline number.

Unlike is_valid_phone, it accepts formatted numbers and the country code, and
checks if the DDD exists.

Args:

- phone (str): The phone number.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_landline_phone
>>> is_valid_landline_phone("(11) 3000-0000")
True
>>> is_valid_landline_phone("(20) 3000-0000")
False
```

### is_valid_mobile_phone

Checks whether a phone number is a valid Brazilian mobile number.

Unlike is_valid_phone, it accepts formatted numbers and the country code, and
checks if the DDD exists.

Args:

- phone (str): The phone number.
- version (int, optional): 1 (default), or 2 to refuse the satellite numbers,
  which start with 700.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_mobile_phone
>>> is_valid_mobile_phone("+55 11 98765-4321")
True
>>> is_valid_mobile_phone("(11) 3000-0000")
False
```

### is_valid_service_phone

Checks whether a phone number is a valid Brazilian service number.

Service numbers are 0800 and similar, 4004 and 3003, and public utility codes
such as 190.

Args:

- phone (str): The phone number.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_service_phone
>>> is_valid_service_phone("0800 123 4567")
True
>>> is_valid_service_phone("190")
True
>>> is_valid_service_phone("(11) 3000-0000")
False
```

## Pix Key

### is_valid_pix_key

Validates a Pix key against the DICT key formats.

Args:

- pix_key (str): The Pix key.
- accept (list[str], optional): The types of key to accept: "cpf", "cnpj",
  "email", "phone" and "evp" (random key). Accepts all by default.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_pix_key
>>> is_valid_pix_key("123.456.789-09")
True
>>> is_valid_pix_key("123.456.789-09", accept=["email"])
False
```

### get_pix_key_info

Identifies the type of a Pix key and returns the key in canonical form.

Args:

- pix_key (str): The Pix key.

Returns:

- PixKeyInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_pix_key_info
>>> get_pix_key_info("(11) 98765-4321")
{'type': 'phone', 'value': '+5511987654321'}
```

## Pix Payload

### generate_pix_payload

Generates the payload of a Pix BR Code, the string behind a Pix QR Code and
behind "Pix copia e cola".

Args:

- merchant_name (str, optional): The name of the receiver, cut at 25
  characters.
- merchant_city (str, optional): The city of the receiver, cut at 15
  characters.
- key (str, optional): The Pix key, for a static payload.
- url (str, optional): The URL of the charge, without "https://", for a dynamic
  payload. Give either this or the key.
- amount (float or Decimal, optional): The amount in reais. The payer chooses
  it if absent. Only with a key.
- txid (str, optional): The identifier of the charge, with up to 25 letters and
  digits. Only with a key.
- description (str, optional): A message to the payer.

Returns:

- str or None: The payload ("copia e cola"), or None if a parameter is invalid.

Example:

```python
>>> from brutils import generate_pix_payload
>>> generate_pix_payload(
...     "Fulano de Tal",
...     "BRASILIA",
...     key="123e4567-e12b-12d1-a456-426655440000",
... )
('00020126580014br.gov.bcb.pix0136123e4567-e12b-12d1-a456-4266554400005204000053039865802BR5913Fulano '
 'de Tal6008BRASILIA62070503***63041D3D')
```

### is_valid_pix_payload

Validates a Pix BR Code payload, the string behind a Pix QR Code and behind
"Pix copia e cola".

Args:

- pix_payload (str): The payload.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_pix_payload
>>> is_valid_pix_payload(
...     "00020126580014br.gov.bcb.pix0136123e4567-e12b-12d1-a456-4266554400005204000053039865802BR5913Fulano de Tal6008BRASILIA62070503***63041D3D",
... )
True
```

### get_pix_payload_info

Splits a Pix BR Code payload, the string behind a Pix QR Code and behind "Pix
copia e cola", into its fields.

Args:

- pix_payload (str): The payload.

Returns:

- PixPayloadInfo or None: The data, or None if the value is invalid or not
  found.

Example:

```python
>>> from brutils import get_pix_payload_info
>>> get_pix_payload_info(
...     "00020126580014br.gov.bcb.pix0136123e4567-e12b-12d1-a456-4266554400005204000053039865802BR5913Fulano de Tal6008BRASILIA62070503***63041D3D",
... )
{'merchant_name': 'Fulano de Tal',
 'merchant_city': 'BRASILIA',
 'point_of_initiation': 'static',
 'key': '123e4567-e12b-12d1-a456-426655440000'}
```

## Email

### is_valid_email

Check if a string corresponds to a valid email address.

Args:

- email (str): The input string to be checked.

Returns:

- bool: True if email is a valid email address, False otherwise.

Example:

```python
from brutils import is_valid_email

>>> is_valid_email("joao.ninguem@gmail.com")
True
>>> is_valid_email(".joao.ninguem@gmail.com")
False
>>> is_valid_email("joao.ninguem@gmail.")
False
>>> is_valid_email("joao ninguem@gmail.com")
False
```


## Number

### convert_number_to_words

Formats an integer as its Brazilian Portuguese cardinal number words ("por
extenso").

Args:

- number (int or float or Decimal): The number. Decimal places are ignored.
- gender (str, optional): "masculine" (default) or "feminine".

Returns:

- str: The number in words, "" if it is invalid or larger than 999 trillion.

Example:

```python
>>> from brutils import convert_number_to_words
>>> convert_number_to_words(1234)
'mil duzentos e trinta e quatro'
>>> convert_number_to_words(2, gender="feminine")
'duas'
```

## Text

### capitalize

Capitalizes a string the way a Brazilian name, company name or address is
written.

Args:

- text (str): The text.
- lower_case_words (list[str], optional): The words kept in lower case, instead
  of the default prepositions.
- upper_case_words (list[str], optional): The words kept in upper case, instead
  of the default acronyms.

Returns:

- str: The capitalized text, "" if the value is not a string.

Example:

```python
>>> from brutils import capitalize
>>> capitalize("MARIA DA SILVA E SOUZA LTDA")
'Maria da Silva e Souza LTDA'
>>> capitalize("santa bárbara d'oeste/sp")
"Santa Bárbara d'Oeste/SP"
```

### remove_accents

Removes diacritical marks (accents, tildes, cedillas) from a string.

Args:

- text (str): The text.

Returns:

- str: The text without accents, "" if the value is not a string.

Example:

```python
>>> from brutils import remove_accents
>>> remove_accents("São João del-Rei")
'Sao Joao del-Rei'
```

## CNH

### is_valid_cnh

Checks if the registration number of a brazilian CNH (Carteira de Habilitação Nacional or Driver's License in En.) is valid.
To be considered valid, the input must be a string containing exactly 11 digits. This function does not verify if the registration number of the CNH is a real one, it only validates it's verification numbers.

Argumentos:

- cnh (str): A string containing the registration nunber of the CNH to be checked.

Retorno:

- bool: True if the CNH number is valid (11 digits), False otherwise.

Exemplo:

```python
>>> from brutils import is_valid_cnh
>>> is_valid_cnh("123456789")
False
>>> is_valid_cnh("A2C45678901")
False
>>> is_valid_cnh("09770304734")
True
>>> is_valid_cnh("097703047-34")
True
```

### format_cnh

Formats a Brazilian CNH number.

Args:

- cnh (str or int): The CNH.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.
- obfuscate (bool, optional): Whether to hide digits with "*". Defaults to
  False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_cnh
>>> format_cnh("97625655678")
'976256556-78'
>>> format_cnh("97625655678", obfuscate=True)
'***256556-**'
```

### parse_cnh

Removes the formatting characters of a CNH and returns only the digits.

Args:

- cnh (str or int): The CNH.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cnh
>>> parse_cnh("976256556-78")
'97625655678'
```

### generate_cnh

Generates a valid random CNH.

Returns:

- str: A valid random value.

Example:

```python
>>> from brutils import generate_cnh
>>> generate_cnh()
"97625655678"
```

## CAEPF

### format_caepf

Formats a CAEPF number with the official mask.

Args:

- caepf (str or int): The CAEPF.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_caepf
>>> format_caepf("29311861000184")
'293.118.610/001-84'
```

### parse_caepf

Removes the formatting characters of a CAEPF and returns only the digits.

Args:

- caepf (str or int): The CAEPF.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_caepf
>>> parse_caepf("293.118.610/001-84")
'29311861000184'
```

### is_valid_caepf

Checks whether a CAEPF number is valid.

Args:

- caepf (str or int): The CAEPF.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_caepf
>>> is_valid_caepf("293.118.610/001-84")
True
>>> is_valid_caepf("293.118.610/001-85")
False
```

## CEI

### format_cei

Formats a CEI number with the usual "00.000.00000/00" mask.

Args:

- cei (str or int): The CEI.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_cei
>>> format_cei("115830024985")
'11.583.00249/85'
```

### parse_cei

Removes the formatting characters of a CEI and returns only the digits.

Args:

- cei (str or int): The CEI.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cei
>>> parse_cei("11.583.00249/85")
'115830024985'
```

### is_valid_cei

Checks whether a CEI number is valid.

Args:

- cei (str or int): The CEI.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cei
>>> is_valid_cei("11.583.00249/85")
True
>>> is_valid_cei("11.583.00249/86")
False
```

## Civil Registry Certificate

### format_certidao

Formats the matrícula of a certidão de registro civil into the printed mask of
the norm.

Args:

- certidao (str or int): The matrícula of the certidão.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_certidao
>>> format_certidao("10453901552013100012021000012321")
'104539 01 55 2013 1 00012 021 0000123 21'
```

### parse_certidao

Removes the formatting characters of the matrícula of a certidão de registro
civil and returns only the digits.

Args:

- certidao (str or int): The matrícula of the certidão.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_certidao
>>> parse_certidao("104539 01 55 2013 1 00012 021 0000123 21")
'10453901552013100012021000012321'
```

### is_valid_certidao

Validates the matrícula of a certidão de registro civil (nascimento, casamento,
óbito and the other acts kept by a serventia de registro civil das pessoas
naturais).

Args:

- certidao (str): The matrícula of the certidão.
- accept (list[str], optional): The types of certidão to accept: "birth",
  "marriage", "religious-marriage", "death", "stillbirth", "banns", "other",
  "emancipation" and "interdiction". Accepts all by default.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_certidao
>>> is_valid_certidao("10453901552013100012021000012321")
True
>>> is_valid_certidao(
...     "10453901552013100012021000012321",
...     accept=["death"],
... )
False
```

### get_certidao_info

Splits the matrícula of a certidão de registro civil into its fields.

Args:

- certidao (str): The matrícula of the certidão.

Returns:

- CertidaoInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_certidao_info
>>> get_certidao_info("10453901552013100012021000012321")
{'registry_cns': '104539',
 'acervo': '01',
 'service': '55',
 'year': 2013,
 'type': 'birth',
 'type_code': 1,
 'book': '00012',
 'page': '021',
 'term': '0000123',
 'check_digits': '21'}
```

## CNO

### format_cno

Formats a CNO number with the official mask.

Args:

- cno (str or int): The CNO.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_cno
>>> format_cno("110840168062")
'11.084.01680/62'
```

### parse_cno

Removes the formatting characters of a CNO and returns only the digits.

Args:

- cno (str or int): The CNO.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cno
>>> parse_cno("11.084.01680/62")
'110840168062'
```

### is_valid_cno

Validates a CNO number, the registration of a construction work with the
Receita Federal.

Args:

- cno (str or int): The CNO.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cno
>>> is_valid_cno("11.084.01680/62")
True
>>> is_valid_cno("11.084.01680/63")
False
```

## CNS

### is_valid_cns

Checks whether a CNS (Cartão Nacional de Saúde) number is valid. It does not
check if the CNS actually exists. A definitive one starts with 1 or 2, and a
provisional one with 7, 8 or 9.

Args:

- cns (str or int): The CNS.

Returns:

- bool: True if the CNS is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cns
>>> is_valid_cns("161243374450004")
True
>>> is_valid_cns("161 2433 7445 0004")
True
>>> is_valid_cns("123456789012345")
False
```

### format_cns

Formats a CNS number in groups of 3, 4, 4 and 4 digits.

Args:

- cns (str or int): The CNS.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_cns
>>> format_cns("161243374450004")
'161 2433 7445 0004'
>>> format_cns("1612")
'161 2'
```

### parse_cns

Removes the formatting characters of a CNS number and returns only the digits.

Args:

- cns (str or int): The CNS.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cns
>>> parse_cns("161 2433 7445 0004")
'161243374450004'
```

### remove_symbols_cns

Removes only the symbols "-", "." and " " of a CNS and keeps the others.

Args:

- cns (str): The CNS.

Returns:

- str: The CNS without these symbols.

Example:

```python
>>> from brutils import remove_symbols_cns
>>> remove_symbols_cns("161 2433 7445 0004")
'161243374450004'
```

### generate_cns

Generates a valid random CNS number.

Args:

- is_final (bool, optional): True (default) for a definitive CNS, False for a
  provisional one.

Returns:

- str: A valid random value.

Example:

```python
>>> from brutils import generate_cns
>>> generate_cns()
"161243374450004"
>>> generate_cns(is_final=False)
"905885616557480"
```

## State Tax Registration

### is_valid_ie

Checks whether a Brazilian state tax registration number (IE) is valid.

Args:

- ie (str, optional): The state tax registration (inscrição estadual).
- uf (str, optional): The two-letter code of the state.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_ie
>>> is_valid_ie("01.349.541/474-57", "AC")
True
>>> is_valid_ie("01.349.541/474-57", "SP")
False
```

## Professional Registration

### is_valid_registro_profissional

Checks the structure of a professional council registration number
(registro/inscrição profissional).

Only the format is checked: these councils do not publish a check digit.

Args:

- registration (str, optional): The registration number.
- council (str, optional): The council: "OAB", "CRM", "CRO", "CRP" or "CRC".
- uf (str, optional): The state the registration must be from. Any state by
  default.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_registro_profissional
>>> is_valid_registro_profissional("123456/SP", "OAB")
True
>>> is_valid_registro_profissional("123456/SP", "OAB", uf="RJ")
False
```

## SUFRAMA

### format_suframa

Formats an Inscrição SUFRAMA as `SS.NNNN.LLD`.

Args:

- suframa (str or int): The Inscrição SUFRAMA.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_suframa
>>> format_suframa("123456789")
'12.3456.789'
```

### parse_suframa

Removes the formatting characters of an Inscrição SUFRAMA and returns only the
digits.

Args:

- suframa (str or int): The Inscrição SUFRAMA.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_suframa
>>> parse_suframa("12.3456.789")
'123456789'
```

### is_valid_suframa

Checks whether an Inscrição SUFRAMA is valid.

Args:

- suframa (str): The Inscrição SUFRAMA.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_suframa
>>> is_valid_suframa("12.3456.789")
True
>>> is_valid_suframa("12.3456.780")
False
```

### generate_suframa

Generates a random Inscrição SUFRAMA with a valid check digit.

Returns:

- str: A valid random value.

Example:

```python
>>> from brutils import generate_suframa
>>> generate_suframa()
"123456789"
```

## License Plate

### is_valid_license_plate

Check if a license plate is valid.
This function does not verify if the license plate is a real license plate;
it only validates the format of the string.

Args:

- license_plate (str): A license plate string.
- type (str): "old_format" (or "LLLNNNN") or "mercosul" (or "LLLNLNN").
                If not specified, checks for one or another.

Returns:

- bool: True if the license plate is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_license_plate
>>> is_valid_license_plate('ABC1234')
True
>>> is_valid_license_plate('def5678', type="old_format")
True
>>> is_valid_license_plate('ABC4E67')
True
>>> is_valid_license_plate('ABC4E67', type="mercosul")
True
>>> is_valid_license_plate('GHI-4567')
False
```

### format_license_plate

Formats a license plate into the correct pattern.
This function receives a license plate in any pattern (LLLNNNN or LLLNLNN)
and returns a formatted version.

Args:

- license_plate (str): A license plate string.

Returns:

- str: The formatted license plate string or
         'None' if the input is invalid.

Example:

```python
>>> from brutils import format_license_plate
>>> format_license_plate("ABC1234")
"ABC-1234"
# old format (contains a dash)
>>> format_license_plate("abc1234")
"ABC-1234"
# old format (contains a dash)
>>> format_license_plate("ABC1D23")
"ABC1D23"
# mercosul format
>>> format_license_plate("abc1d23")
"ABC1D23"
# mercosul format
>>> format_license_plate("ABCD123")
None
```

### remove_symbols_license_plate

Removes the dash (-) symbol from a license plate string.

Args:

- license_plate_number (str): A license plate number containing symbols to
                                be removed.

Returns:

- str: The license plate number with the specified symbols removed.

Example:

```python
from brutils import remove_symbols_license_plate
>>> remove_symbols_license_plate("ABC-123")
"ABC123"
>>> remove_symbols_license_plate("abc123")
"abc123"
>>> remove_symbols_license_plate("ABCD123")
"ABCD123"
>>> remove_symbols_license_plate("@abc#-#123@")
"@abc##123@"
```

### generate_license_plate

Generate a valid license plate in the given format. In case no format is
provided, it will return a license plate in the Mercosul format.

Args:

- format (str): The desired format for the license plate.
                  'LLLNNNN' for the old pattern or 'LLLNLNN' for the
                   Mercosul one. Default is 'LLLNLNN'

Returns:

- str: A randomly generated license plate number or
         'None' if the format is invalid.

Example:

```python
from brutils import generate_license_plate
>>> generate_license_plate()
"ABC1D23"
>>> generate_license_plate(format="LLLNLNN")
"ABC4D56"
>>> generate_license_plate(format="LLLNNNN")
"ABC123"
>>> generate_license_plate(format="invalid")
None
```

### convert_license_plate_to_mercosul

Converts an old pattern license plate (LLLNNNN) to a Mercosul format
(LLLNLNN).

Args:

- license_plate (str): A string of proper length representing the
                         old pattern license plate.

Returns:

- str: The converted Mercosul license plate (LLLNLNN) or
         'None' if the input is invalid.

Example:

```python
>>> from brutils import convert_license_plate_to_mercosul
>>> convert_license_plate_to_mercosul("ABC123")
"ABC1C34"
>>> convert_license_plate_to_mercosul("abc123")
"ABC1C34"
>>> convert_license_plate_to_mercosul("ABC1D23")
None
```

### get_format_license_plate

Return the format of a license plate. 'LLLNNNN' for the old pattern and
'LLLNLNN' for the Mercosul one.

Args:

- license_plate (str): A license plate string without symbols.

Returns:

- str: The format of the license plate (LLLNNNN, LLLNLNN) or
          'None' if the format is invalid.

Example:

```python
from brutils import get_format_license_plate
>>> get_format_license_plate("ABC1234")
"LLLNNNN"
>>> get_format_license_plate("abc1234")
"LLLNNNN"
>>> get_format_license_plate("ABC1D23")
"LLLNLNN"
>>> get_format_license_plate("abc1d23")
"LLLNLNN"
>>> get_format_license_plate("ABCD123")
None
```

### parse_license_plate

Removes the formatting characters of a license plate and returns only the
letters and digits, in upper case.

Args:

- license_plate (str): The license plate.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_license_plate
>>> parse_license_plate("abc-1234")
'ABC1234'
```

## GTIN

### is_valid_gtin

Checks whether a GTIN is valid.

Args:

- gtin (str): The GTIN (barcode number).
- lengths (list[int], optional): The lengths to accept: 8, 12, 13 and 14.
  Accepts all by default.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_gtin
>>> is_valid_gtin("7890000000017")
True
>>> is_valid_gtin("7890000000017", lengths=[8])
False
```

### get_gtin_info

Reads the fields of a GTIN.

Args:

- gtin (str): The GTIN (barcode number).

Returns:

- GtinInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_gtin_info
>>> get_gtin_info("17890000000014")
{'type': 'GTIN-14',
 'length': 14,
 'prefix': '789',
 'is_brazilian': True,
 'is_restricted_circulation': False,
 'check_digit': 4}
```

## ISBN

### format_isbn

Formats an ISBN-13 with hyphens between its elements.

Args:

- isbn (str): The ISBN-13.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_isbn
>>> format_isbn("9788533302273")
'978-85-333-0227-3'
```

### parse_isbn

Removes the label and the formatting characters of an ISBN and returns only the
digits.

Args:

- isbn (str): The ISBN-13.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_isbn
>>> parse_isbn("ISBN 978-85-333-0227-3")
'9788533302273'
```

### is_valid_isbn

Checks whether an ISBN-13 is valid.

Args:

- isbn (str): The ISBN-13.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_isbn
>>> is_valid_isbn("978-85-333-0227-3")
True
>>> is_valid_isbn("978-85-333-0227-4")
False
```

### get_isbn_info

Splits an ISBN-13 into its elements.

Args:

- isbn (str): The ISBN-13.

Returns:

- IsbnInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_isbn_info
>>> get_isbn_info("9788533302273")
{'isbn': '9788533302273',
 'prefix': '978',
 'registration_group': '85',
 'registrant': '333',
 'publication': '0227',
 'check_digit': 3,
 'agency': 'Brazil',
 'is_brazilian': True}
```

## VIN

### is_valid_vin

Checks whether a VIN (Vehicle Identification Number / chassi) is valid.

Args:

- vin (str): The VIN (chassis number).
- check_digit (bool, optional): Whether to check the ninth character. Not every
  market uses it, and Brazil does not require it. Defaults to False.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_vin
>>> is_valid_vin("1HGCM82633A004352")
True
>>> is_valid_vin("1HGCM82633A004353", check_digit=True)
False
>>> is_valid_vin("1HGCM82643A004352", check_digit=True)
False
```

## PIS

### is_valid_pis

Verifies if the PIS/PASEP number is valid. Only numbers, formatted as a string. It does not check if the PIS/PASEP actually exists.

References:

- <https://www.macoratti.net/alg_pis.htm>.

Args:

- pis (str): PIS number as a string with the proper length.

Returns:

- bool: True if the PIS is valid, False otherwise.

Example:

```python
from brutils import is_valid_pis
>>> is_valid_pis("82178537464")
False
>>> is_valid_pis("12082043519")
True
```

### format_pis

Formats a valid PIS (Programa de Integração Social) string with symbols and adds standard formatting symbols for display.

Args:

- pis (str): A valid string of PIS containing only numbers.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.
- obfuscate (bool, optional): Whether to hide digits with "*". Defaults to
  False.

Returns:

- str: A formatted PIS string with standard visual aid symbols or None if the input is invalid.

Example:

```python
from brutils import format_pis
>>> format_pis("17033259504")
'170.33259.50-4'
>>> format_pis("12013128292")
'120.13128.29-2'
```

### remove_symbols_pis

This function takes a string of PIS (Programa de Integração Social) with formatting symbols and returns a clean version without certain symbols. It intentionally removes only the symbols "-" and ".", leaving other symbols untouched.

Args:

- pis (str): A string of PIS that may contain formatting symbols.

Returns:

- str: A clean string of PIS without formatting symbols.

Example:

```python
from brutils import remove_symbols_pis
>>> remove_symbols_pis('170.33259.50-4')
'17033259504'
>>> remove_symbols_pis("123.456.789-09")
'12345678909'
>>> remove_symbols_pis('/._')
'/_'
```

### generate_pis

Generates a string of digits containing a random valid Brazilian PIS number.

Returns:

- str: A randomly generated valid PIS number as a string.

Example:

```python
from brutils import generate_pis
>>> generate_pis()
'61352489741'
>>> generate_pis()
'73453349671'
```

### parse_pis

Removes the formatting characters of a PIS number and returns only the digits.

Args:

- pis (str or int): The PIS.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_pis
>>> parse_pis("123.45678.90-9")
'12345678909'
```

## Legal Process

## is_valid_legal_process

Check if a legal process ID is valid.

This function does not verify if the legal process ID is a real legal
process ID; it only validates the format of the string.

Args:

- legal_process_id (str): A digit-only string representing the legal
                            process ID.

Returns:

- bool: True if the legal process ID is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_legal_process
>>> is_valid_legal_process('10188748320234018200')
True
>>> is_valid_legal_process('45532347020234025107')
True
>>> is_valid_legal_process('00000000000000000000')
False
>>> is_valid_legal_process('455323423QQWEQWSsasd&*(()')
False
>>>
```

### format_legal_process

Format a legal process ID into a standard format.

Args:

- legal_process_id (str): A 20-digits string representing the legal
                            process ID.
- pad (bool, optional): Whether to add the zeros missing on the left. Symbols
  and integers are accepted then. Defaults to False.

Returns:

- str: The formatted legal process ID or None if the input is invalid.

Example:

```python
>>> from brutils import format_legal_process
>>> format_legal_process('23141945820055070079')
'2314194-58.2005.5.07.0079'
>>> format_legal_process('00000000000000000000')
'0000000-00.0000.0.00.0000'
>>> format_legal_process("123")
None
>>> format_legal_process('2080-25.2012.5.15.0049', pad=True)
'0002080-25.2012.5.15.0049'
```

### remove_symbols_legal_process

Removes specific symbols from a given legal process.

This function takes a legal process as input and removes all occurrences
of the '.' and '-' characters from it.

Args:

- legal_process (str): A legal process containing symbols to be removed.

Returns:

- str: The legal process string with the specified symbols removed.

Example:

```python
from brutils import remove_symbols_legal_process
>>> remove_symbols_legal_process("6439067-89.2023.4.04.5902")
"64390678920234045902"
>>> remove_symbols_legal_process("4976023-82.2012.7.00.2263")
"49760238220127002263"
>>> remove_symbols_legal_process("4976023-82.2012.7.00.2263*!*&#")
"49760238220127002263*!*&#"
```

### generate_legal_process

Generate a random legal process ID number.

Args:

- year (int): The year for the legal process ID (default is the current
                year).
                The year should not be in the past
- orgao (int): The organization code (1-9) for the legal process ID
                 (default is random).

Returns:

- str: A randomly generated legal process ID.
         None if one of the arguments is invalid.

Example:

```python
>>> from brutils import generate_legal_process
>>> generate_legal_process()
"84285857720267050401"
>>> generate_legal_process(year=2027)
"46214128120273030000"
>>> generate_legal_process(orgao=5)
"42643452820265130129"
>>> generate_legal_process(year=2027, orgao=4)
"09392462020274013701"
```

### parse_legal_process

Removes the formatting characters of a court case number and returns only the
digits.

Args:

- legal_process_id (str or int): The legal process number.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_legal_process
>>> parse_legal_process("0002080-25.2012.5.15.0049")
'00020802520125150049'
```

### get_legal_process_info

Reads the fields of a processo jurídico number (NNNNNNN-DD.AAAA.J.TR.OOOO).

Args:

- legal_process_id (str): The legal process number.

Returns:

- LegalProcessInfo or None: The data, or None if the value is invalid or not
  found.

Example:

```python
>>> from brutils import get_legal_process_info
>>> get_legal_process_info("0002080-25.2012.5.15.0049")
{'sequential_number': '0002080',
 'check_digits': '25',
 'year': 2012,
 'segment': 'labor',
 'segment_code': '5',
 'tribunal_code': '15',
 'origin_unit': '0049'}
```

## Voter ID

### is_valid_voter_id

Check if a Brazilian voter id number is valid.
It does not verify if the voter id actually exists.

References:

- <https://pt.wikipedia.org/wiki/T%C3%ADtulo_de_eleitor>,
- <http://clubes.obmep.org.br/blog/a-matematica-nos-documentos-titulo-de-eleitor/>

Args:

- voter_id(str): string representing the voter id to be verified.

Returns:

- bool: True if the voter id is valid. False otherwise.

Example:

```python
>>> from brutils import is_valid_voter_id
>>> is_valid_voter_id('123456789011')
False
>>> is_valid_voter_id('427503840213')
True
```

### format_voter_id

Formats a voter ID number for visual display.

This function takes a voter ID string containing only numbers as input
and adds the standard formatting spaces for display.

Arguments:
  * voter_id (str): A voter ID string containing only numbers.
  * pad (bool, optional): Whether to add the zeros missing on the left.
    Defaults to False.
  * obfuscate (bool, optional): Whether to hide digits with "*". Defaults to
    False.

Returns:
  * str: The formatted voter ID with spaces if valid.
         Returns None if not valid.

Example:

```python
>>> from brutils import format_voter_id
>>> format_voter_id("246593980493")
'2465 9398 04 93'
>>> format_voter_id("202715292895")
'2027 1529 28 95'
>>> format_voter_id("739035552205")
>>>
```

### generate_voter_id

Generate a valid random Voter ID string of digits from an informed Brazilian federation union.

Args:
  * federative_union(str): federative union for the voter id that will be generated. The default value "ZZ" is used for voter IDs issued to foreigners.

Returns:
  * str: A randomly generated valid voter ID.

Example:

```python
>>> from brutils import generate_voter_id
>>> generate_voter_id()
'183475722801'
>>> generate_voter_id(federative_union ="MG")
'950125640248'
```

### parse_voter_id

Removes the formatting characters of a voter ID and returns only the digits.

Args:

- voter_id (str or int): The voter ID.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_voter_id
>>> parse_voter_id("6908 4709 28 28")
'690847092828'
```

### get_voter_id_info

Reads the fields of a voter ID (título de eleitor).

Args:

- voter_id (str): The voter ID.

Returns:

- VoterIdInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_voter_id_info
>>> get_voter_id_info("1023 8501 06 71")
{'sequential_number': '10238501',
 'federative_union': '06',
 'state_code': 'PR',
 'check_digits': '71'}
```

## IBGE

### convert_code_to_uf

> **Deprecated**: it still works, but use
> [get_state_by_ibge_code](#get_state_by_ibge_code) in new code.

Converts a given IBGE code (2-digit string) to its corresponding UF (state abbreviation).

Args:
  * code (str): The 2-digit IBGE code to be converted.

Retorna:
  * str or None: The UF code corresponding to the IBGE code, or None if the
                 IBGE code is invalid.

Exemplo:

```python
>>> from brutils.ibge.uf import convert_code_to_uf
>>> convert_code_to_uf("12")
'AC'
>>> convert_code_to_uf("33")
'RJ'
>>> convert_code_to_uf("99")
>>>
```

### get_code_by_municipality_name

Returns the IBGE code for a given municipality name and uf code.

This function takes a string representing a municipality's name
and uf's code and returns the corresponding IBGE code (string). The function
will handle names by ignoring differences in case, accents, and
treating the character ç as c and ignoring case differences for the uf code.

Args:
  * municipality_name (str): The name of the municipality.
  * uf (str): The uf code of the state.

Returns:
  * str: The IBGE code of the municipality. Returns None if the name is not valid or does not exist.

Example:

```python
>>> from brutils import get_code_by_municipality_name
>>> get_code_by_municipality_name("São Paulo", "SP")
"3550308"
>>> get_code_by_municipality_name("goiania", "go")
"5208707"
>>> get_code_by_municipality_name("Conceição do Coité", "BA")
"2908408"
>>> get_code_by_municipality_name("conceicao do Coite", "Ba")
"2908408"
>>> get_code_by_municipality_name("Municipio Inexistente", "")
None
>>> get_code_by_municipality_name("Municipio Inexistente", "RS")
None
```

### get_municipality_by_code

Returns the municipality name and UF for a given IBGE code.

Args:
  * code (str): The IBGE code of the municipality.

Returns:
  * tuple: Returns a tuple formatted as ("Município", "UF").
  * None: Returns None if the code is not valid.

Example:

```python
>>> from brutils import get_municipality_by_code
>>> get_municipality_by_code(3550308)
("São Paulo", "SP")
```

### convert_uf_to_name

> **Deprecated**: it still works, but use
> [get_state_name_by_code](#get_state_name_by_code) in new code.

Converts a Brazilian UF code (e.g., 'SP') to the state's full name ('São Paulo').

The lookup is case-insensitive and ignores surrounding whitespace.

Args:
  * uf (str): Two-letter UF code.

Returns:
  * str | None: The full state name if found, or ``None`` if the code is invalid.

Example:

```python
>>> from brutils.ibge.uf import convert_uf_to_name
>>> convert_uf_to_name('SP')
'São Paulo'
>>> convert_uf_to_name('rj')
'Rio de Janeiro'
```

### convert_name_to_uf

> **Deprecated**: it still works, but use
> [get_state_code_by_name](#get_state_code_by_name) in new code.

Converts a Brazilian state name to its UF code.

This function takes the full name of a Brazilian state and returns its corresponding two-letter UF code. The comparison is case-insensitive and ignores accents.

Args:
  * state_name (str): The full name of the state (e.g., 'São Paulo', 'sao paulo').

Returns:
  * str | None: The UF code if found, or None if the state name is invalid.

Example:

```python
>>> from brutils.ibge.uf import convert_name_to_uf
>>> convert_name_to_uf('São Paulo')
'SP'
>>> convert_name_to_uf('sao paulo')
'SP'
>>> convert_name_to_uf('Rio de Janeiro')
'RJ'
>>> convert_name_to_uf('rio de janeiro')
'RJ'
>>> convert_name_to_uf('Invalid State')
>>>
```

### get_municipalities

Returns Brazilian municipalities published by the IBGE, optionally filtered by
state.

The list is a copy inside the package: it does not access the network.

Args:

- uf (str, optional): The two-letter code of the state. The municipalities of
  all the states are returned when it is not given, and None is invalid.

Returns:

- list[Municipality]: The list, empty if nothing is found.

Example:

```python
>>> from brutils import get_municipalities
>>> get_municipalities("DF")
[{'code': '5300108', 'name': 'Brasília', 'state_code': 'DF'}]
```

### get_municipalities_by_area_code

Gets the Brazilian municipalities that dial a DDD (area code).

Args:

- area_code (str or int): The DDD.

Returns:

- list[Municipality]: The list, empty if nothing is found.

Example:

```python
>>> from brutils import get_municipalities_by_area_code
>>> get_municipalities_by_area_code("68")[0]
{'code': '1200013', 'name': 'Acrelândia', 'state_code': 'AC'}
```

### get_states

Gets a list of all Brazilian states with their codes and names.

Returns:

- list[State]: The list, empty if nothing is found.

Example:

```python
>>> from brutils import get_states
>>> get_states()[0]
{'code': 'AC',
 'name': 'Acre',
 'region_code': 'N',
 'region_name': 'Norte',
 'ibge_code': 12}
```

### get_states_by_region

Gets the Brazilian states of a region (Grande Região).

Args:

- region_code (str): The region: "N", "NE", "SE", "S" or "CO".

Returns:

- list[State]: The list, empty if nothing is found.

Example:

```python
>>> from brutils import get_states_by_region
>>> [state["code"] for state in get_states_by_region("S")]
['PR', 'RS', 'SC']
```

### get_state_by_ibge_code

Gets the Brazilian state whose 2-digit IBGE code ("cUF", the Código da Unidade
da Federação) matches the given value.

Args:

- code (str or int): The IBGE code of the state, with 2 digits.

Returns:

- State or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_state_by_ibge_code
>>> get_state_by_ibge_code("35")
{'code': 'SP',
 'name': 'São Paulo',
 'region_code': 'SE',
 'region_name': 'Sudeste',
 'ibge_code': 35}
```

### get_state_by_cep

Gets the Brazilian state a CEP belongs to, from the CEP ranges of each state.

Args:

- cep (str or int): The CEP.

Returns:

- State or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_state_by_cep
>>> get_state_by_cep("01310-100")
{'code': 'SP',
 'name': 'São Paulo',
 'region_code': 'SE',
 'region_name': 'Sudeste',
 'ibge_code': 35}
```

### get_state_capital

Gets the capital of a Brazilian state as a municipality.

Args:

- uf (str): The two-letter code of the state.

Returns:

- Municipality or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_state_capital
>>> get_state_capital("SP")
{'code': '3550308', 'name': 'São Paulo', 'state_code': 'SP'}
```

### get_timezone_by_state

Gets the IANA time zone database name (tzdata zone) for a Brazilian state.

Args:

- uf (str): The two-letter code of the state.

Returns:

- str or None: The time zone of the capital, or None if the state does not
  exist.

Example:

```python
>>> from brutils import get_timezone_by_state
>>> get_timezone_by_state("AM")
'America/Manaus'
```

### get_regions

Gets the five Brazilian regions (Grandes Regiões) with their codes and IBGE
identifiers.

Returns:

- list[Region]: The list, empty if nothing is found.

Example:

```python
>>> from brutils import get_regions
>>> get_regions()
[{'code': 'N', 'name': 'Norte', 'ibge_code': 1},
 {'code': 'NE', 'name': 'Nordeste', 'ibge_code': 2},
 {'code': 'SE', 'name': 'Sudeste', 'ibge_code': 3},
 {'code': 'S', 'name': 'Sul', 'ibge_code': 4},
 {'code': 'CO', 'name': 'Centro-Oeste', 'ibge_code': 5}]
```

### get_state_code_by_name

Gets the code of a Brazilian state from its name. Accents, case and extra
whitespace are ignored.

Args:

- name (str): The name of the state.

Returns:

- str or None: The code, None if the name is not found.

Example:

```python
>>> from brutils import get_state_code_by_name
>>> get_state_code_by_name("São Paulo")
'SP'
>>> get_state_code_by_name("rio  grande do sul")
'RS'
```

### get_state_name_by_code

Gets the name of a Brazilian state from its code. Case and surrounding
whitespace are ignored.

Args:

- code (str): The code of the state.

Returns:

- str or None: The name, None if the code is not found.

Example:

```python
>>> from brutils import get_state_name_by_code
>>> get_state_name_by_code("SP")
'São Paulo'
>>> get_state_name_by_code("rj")
'Rio de Janeiro'
```

## Area Code

### get_area_code_info

Gets the state (and its region) that a Brazilian DDD (area code) belongs to.

Args:

- area_code (str or int): The DDD.

Returns:

- AreaCodeInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_area_code_info
>>> get_area_code_info("61")
{'area_code': 61,
 'state_code': 'DF',
 'state_name': 'Distrito Federal',
 'region_code': 'CO',
 'region_name': 'Centro-Oeste',
 'state_codes': ['DF', 'GO']}
```

### get_area_codes_by_state

Gets every DDD (area code) that serves a Brazilian state, under the Plano Geral
de Numeração.

Args:

- uf (str): The two-letter code of the state.

Returns:

- list[int]: The list, empty if nothing is found.

Example:

```python
>>> from brutils import get_area_codes_by_state
>>> get_area_codes_by_state("SC")
[42, 47, 48, 49]
```

### get_area_code_by_municipality_code

Gets the DDD (area code) in force for a Brazilian municipality, from its
7-digit IBGE code.

Args:

- code (str or int): The IBGE code of the municipality, with 7 digits.

Returns:

- int or None: The DDD, or None if the municipality does not exist.

Example:

```python
>>> from brutils import get_area_code_by_municipality_code
>>> get_area_code_by_municipality_code("3550308")
11
```

## Holidays

### is_holiday

Checks if a given date is a national or state holiday in Brazil.

This function takes a `datetime` object as the date and an optional state abbreviation (UF) to specify state holidays. It returns `True` if the date is a holiday, `False` if it’s not, or `None` if the date or UF are invalid. Note that the function does not cover municipal holidays.

Args:

- `date (datetime)`: The date to be checked.
- `uf (str, optional)`: The state abbreviation (UF) to check for state holidays. If not provided, only national holidays are considered.

Returns:

- `bool | None`: `True` if the date is a holiday, `False` if it’s not, or `None` if the date or UF are invalid.

Example:

```python
>>> from datetime import datetime
>>> from brutils import is_holiday
>>> is_holiday(datetime(2024, 1, 1))
True
>>> is_holiday(datetime(2024, 1, 2))
False
>>> is_holiday(datetime(2024, 3, 2), uf="SP")
False
>>> is_holiday(datetime(2024, 12, 25), uf="RJ")
True
```

### get_holidays

Gets all Brazilian holidays for a year.

Each holiday is listed only in the years its law was in force. Municipal
holidays are not included.

Args:

- year (int, optional): The year, from 1900 to 2099.
- uf (str, optional): The two-letter code of the state whose holidays are
  included. Only the national ones count when it is not given, and None is
  invalid.

Returns:

- list[Holiday]: The name, date and type ("national", "state", "optional" or
  "religious") of each holiday, in order.

Example:

```python
>>> from brutils import get_holidays
>>> get_holidays(2024)[0]
{'name': 'Ano novo',
 'date': datetime.date(2024, 1, 1),
 'type': 'national'}
>>> [h["name"] for h in get_holidays(2024, "SP") if h["type"] == "state"]
['Revolução Constitucionalista']
```

### is_business_day

Checks whether a date is a Brazilian business day (dia útil).

Args:

- target_date (date): The date.
- uf (str, optional): The two-letter code of the state whose holidays are
  included. Only the national ones count when it is not given, and None is
  invalid.
- include_optional (bool, optional): Whether optional holidays, such as
  Carnaval and Corpus Christi, are days off. Defaults to True.
- include_saturday (bool, optional): Whether Saturday is a business day.
  Defaults to False.

Returns:

- bool: True for a business day, False otherwise or if the date or the state is
  invalid.

Example:

```python
>>> from datetime import date
>>> from brutils import is_business_day
>>> is_business_day(date(2024, 7, 8))
True
>>> is_business_day(date(2024, 7, 9), uf="SP")
False
```

### add_business_days

Adds a number of Brazilian business days (dias úteis) to a date.

Args:

- target_date (date): The date.
- amount (int or float): The number of business days. Negative numbers go the
  other way.
- uf (str, optional): The two-letter code of the state whose holidays are
  included. Only the national ones count when it is not given, and None is
  invalid.
- include_optional (bool, optional): Whether optional holidays, such as
  Carnaval and Corpus Christi, are days off. Defaults to True.
- include_saturday (bool, optional): Whether Saturday is a business day.
  Defaults to False.

Returns:

- date or None: The date found, or None if a parameter is invalid.

Example:

```python
>>> from datetime import date
>>> from brutils import add_business_days
>>> add_business_days(date(2024, 12, 24), 1)
datetime.date(2024, 12, 26)
```

### sub_business_days

Subtracts a number of Brazilian business days (dias úteis) from a date.

Args:

- target_date (date): The date.
- amount (int or float): The number of business days. Negative numbers go the
  other way.
- uf (str, optional): The two-letter code of the state whose holidays are
  included. Only the national ones count when it is not given, and None is
  invalid.
- include_optional (bool, optional): Whether optional holidays, such as
  Carnaval and Corpus Christi, are days off. Defaults to True.
- include_saturday (bool, optional): Whether Saturday is a business day.
  Defaults to False.

Returns:

- date or None: The date found, or None if a parameter is invalid.

Example:

```python
>>> from datetime import date
>>> from brutils import sub_business_days
>>> sub_business_days(date(2024, 12, 26), 1)
datetime.date(2024, 12, 24)
```

### difference_in_business_days

Counts the number of Brazilian business days (dias úteis) between two dates.

Args:

- later_date (date): The later date.
- earlier_date (date): The earlier date.
- uf (str, optional): The two-letter code of the state whose holidays are
  included. Only the national ones count when it is not given, and None is
  invalid.
- include_optional (bool, optional): Whether optional holidays, such as
  Carnaval and Corpus Christi, are days off. Defaults to True.
- include_saturday (bool, optional): Whether Saturday is a business day.
  Defaults to False.

Returns:

- int or None: The number of business days, negative if the dates are swapped,
  or None if a parameter is invalid. The earlier date counts, the later one
  does not.

Example:

```python
>>> from datetime import date
>>> from brutils import difference_in_business_days
>>> difference_in_business_days(
...     date(2024, 12, 31),
...     date(2024, 12, 23),
... )
5
```

## Monetary

### format_currency

Formats a number following the Brazilian monetary standard. The number will be
formatted by adding the R$ symbol as a prefix, a comma as a decimal separator, and a
period as a thousands grouper.

Args:
  * value (float, int, str or Decimal): A number with or without decimal places.
  * symbol (bool, optional): Whether to add the R$ symbol. Defaults to True.
  * precision (int, optional): The number of decimal places, from 0 to 20. Defaults to 2.

Returns:
  * str or None: The number formatted following the Brazilian standard.

Example:

```python
>>> from brutils.currency import format_currency
>>> format_currency(1259.03)
'R$ 1.259,03'
>>> format_currency(0)
'R$ 0,00'
>>> format_currency(1234.5, symbol=False, precision=3)
'1.234,500'
>>> format_currency("not a number")
None
```

### convert_real_to_text

> **Deprecated**: it still works, but use
> [convert_currency_to_words](#convert_currency_to_words) in new code.

Converts a given monetary value in Brazilian Reais to its textual representation. It takes a decimal number representing a monetary value in Reais and converts it to a string with the amount written out in Brazilian Portuguese. It handles both the integer part (Reais) and the fractional part (centavos), respecting the correct grammar for singular and plural cases, as well as special cases like zero and negative values.

Args:

- amount (decimal): The monetary value to be converted into text.
  - The integer part represents Reais.
  - The decimal part represents centavos.
  - 2 decimal places

Returns:

- str: A string with the monetary value written out in Brazilian Portuguese.
  - Returns "Zero reais" for a value of 0.00.
  - Returns None if the amount is invalid or absolutely greater than 1 quadrillion.
  - Handles negative values, adding "Menos" at the beginning of the string.

Limitations:
  - This function may lose precision by ±1 cent for cases where the absolute value
    is beyond trillions due to floating-point rounding errors.

Example:

```python
>>> from brutils.currency import convert_real_to_text
>>> convert_real_to_text(1523.45)
'Mil, quinhentos e vinte e três reais e quarenta e cinco centavos'
>>> convert_real_to_text(0.01)
'Um centavo'
>>> convert_real_to_text(0.00)
'Zero reais'
>>> convert_real_to_text(-50.25)
'Menos cinquenta reais e vinte e cinco centavos'
>>> convert_real_to_text("invalid")
None
```

### parse_currency

Parses a string in Brazilian currency format into a number.

Args:

- value (str): The text, such as "R$ 1.234,56".
- precision (int or float, optional): The number of decimal places of a text
  without separators: "123456" is 1234.56. Defaults to 2.

Returns:

- float: The number, 0.0 if the text has no digits.

Example:

```python
>>> from brutils import parse_currency
>>> parse_currency("R$ 1.234,56")
1234.56
>>> parse_currency("-10,5")
-10.5
```

### convert_currency_to_words

Writes an amount in reais in words. Digits past the cents are dropped.

Args:

- amount (int or float or Decimal): The amount.

Returns:

- str: The amount in lowercase words, "" if it is invalid.

Example:

```python
>>> from brutils import convert_currency_to_words
>>> convert_currency_to_words(1523.45)
'mil quinhentos e vinte e três reais e quarenta e cinco centavos'
>>> convert_currency_to_words(-1)
'menos um real'
>>> convert_currency_to_words(1000000)
'um milhão de reais'
```

## Boleto

### format_boleto

Formats a value as a Brazilian boleto.

Args:

- boleto (str or int): The boleto, as "linha digitável" or barcode.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_boleto
>>> format_boleto("00190000090114971860168524522114675860000102656")
'00190.00009 01149.718601 68524.522114 6 75860000102656'
```

### parse_boleto

Removes the formatting characters of a boleto and returns only the digits.

Args:

- boleto (str or int): The boleto, as "linha digitável" or barcode.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_boleto
>>> parse_boleto(
...     "00190.00009 01149.718601 68524.522114 6 75860000102656",
... )
'00190000090114971860168524522114675860000102656'
```

### is_valid_boleto

Checks whether a boleto number is valid.

Accepts bank slips and collection slips (taxes and utility bills), as "linha
digitável" or barcode.

Args:

- boleto (str): The boleto, as "linha digitável" or barcode.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_boleto
>>> is_valid_boleto("00190000090114971860168524522114675860000102656")
True
>>> is_valid_boleto("00190000090114971860168524522114675860000102657")
False
```

### get_boleto_info

Extracts information from a boleto.

"amount" is in cents. Collection slips ("arrecadação") also have "type",
"segment", "value" (in reais) and "has_effective_value".

Args:

- boleto (str): The boleto, as "linha digitável" or barcode.
- reference_date (date, optional): The date used to read the due date factor,
  which restarts every 9000 days. Defaults to today.

Returns:

- BoletoInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_boleto_info
>>> get_boleto_info("00190000090114971860168524522114675860000102656")
{'amount': 102656,
 'expiration_date': datetime.date(2018, 7, 15),
 'bank_code': '001'}
>>> get_boleto_info(
...     "846100000005246100291102005460339004695895061080",
... )
{'amount': 2461,
 'expiration_date': None,
 'bank_code': '',
 'type': 'arrecadacao',
 'segment': 4,
 'value': 24.61,
 'has_effective_value': True}
```

### generate_boleto

Generates a valid random boleto number.

Args:

- type (str, optional): "bancario" (default) or "arrecadacao" (taxes and
  utility bills).

Returns:

- str: A valid random value.

Example:

```python
>>> from brutils import generate_boleto
>>> generate_boleto()
"00190000090114971860168524522114675860000102656"
```

## Bank

### get_banks

Returns every Brazilian bank with a compensation code (COMPE) from the STR
(Sistema de Transferência de Reservas) participants list that Banco Central do
Brasil publishes.

The list is a copy inside the package: it does not access the network.

Returns:

- list[Bank]: The code (COMPE), ISPB and name of each bank.

Example:

```python
>>> from brutils import get_banks
>>> get_banks()[0]
{'code': '001', 'ispb': '00000000', 'name': 'Banco do Brasil S.A.'}
```

### get_bank_by_code

Looks up a Brazilian bank by its compensation code (COMPE).

Args:

- code (str or int): The COMPE code.

Returns:

- Bank or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_bank_by_code
>>> get_bank_by_code("001")
{'code': '001', 'ispb': '00000000', 'name': 'Banco do Brasil S.A.'}
```

### get_bank_by_ispb

Looks up a Brazilian bank by its ISPB (Identificador do Sistema de Pagamentos
Brasileiro), which may be alphanumeric.

Args:

- ispb (str or int): The ISPB code, with 8 characters.

Returns:

- Bank or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_bank_by_ispb
>>> get_bank_by_ispb("60701190")
{'code': '341', 'ispb': '60701190', 'name': 'ITAÚ UNIBANCO S.A.'}
```

## Bank Account

### is_valid_bank_account

Validates a Brazilian bank account.

Banco do Brasil, Santander, Banrisul, Caixa, Bradesco, Nubank, Itaú, HSBC and
Citibank have their own algorithm. The banks that do not publish one only have
the format checked, and the others use the usual modulus 10 and 11.

Args:

- bank_code (str, optional): The COMPE code of the bank, with 3 digits.
- agency (str, optional): The branch, without its check digit.
- account (str, optional): The account, without its check digit.
- digit (str, optional): The check digit of the account.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_bank_account
>>> is_valid_bank_account("001", "1584", "00210169", "6")
True
>>> is_valid_bank_account("001", "1584", "00210169", "7")
False
```

## Credit Card

### is_valid_credit_card

Validates a payment card number (credit or debit) with the Luhn algorithm.

Args:

- credit_card (str or int): The card number.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_credit_card
>>> is_valid_credit_card("4111 1111 1111 1111")
True
>>> is_valid_credit_card("4111 1111 1111 1112")
False
```

## IBAN

### format_iban

Formats an IBAN in the ISO 13616 print grouping, with blocks of 4 characters.

Args:

- iban (str): The IBAN.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_iban
>>> format_iban("BR1500000000000010932840814P2")
'BR15 0000 0000 0000 1093 2840 814P 2'
```

### parse_iban

Removes IBAN formatting characters, upper-cases the result and returns the
compact IBAN.

Args:

- iban (str or int): The IBAN.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_iban
>>> parse_iban("BR15 0000 0000 0000 1093 2840 814P 2")
'BR1500000000000010932840814P2'
```

### is_valid_iban

Checks whether a Brazilian IBAN is valid.

Args:

- iban (str): The IBAN.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_iban
>>> is_valid_iban("BR1500000000000010932840814P2")
True
>>> is_valid_iban("BR1600000000000010932840814P2")
False
```

### get_iban_info

Splits a Brazilian IBAN into its fields.

Args:

- iban (str): The IBAN.

Returns:

- IbanInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_iban_info
>>> get_iban_info("BR1500000000000010932840814P2")
{'country_code': 'BR',
 'check_digits': '15',
 'bank_ispb': '00000000',
 'branch': '00001',
 'account': '0932840814',
 'account_type': 'P',
 'owner': '2'}
```

## Legal Nature

### is_valid_legal_nature

Validates if the given code exists in the official table. Accepts `NNNN` or `NNN-N`.
The value is **normalized** before checking: removes spaces, keeps only digits, and accepts a hyphen between the 3rd and 4th digits.

**Arguments**
- `code (str)`: 4-digit code (e.g.: `"2062"` or `"206-2"`)

**Returns**
- `bool`: `True` if it exists in the table, `False` otherwise.

**Example**
```python
>>> from brutils import legal_nature
>>> legal_nature.is_valid("2062")
True
>>> legal_nature.is_valid("206-2")
True
>>> legal_nature.is_valid("9999")
False
```

### get_legal_nature_description

Returns the **official description** for the Legal Nature code. Accepts `NNNN` or `NNN-N`. Applies the same normalization as `is_valid`.

**Arguments**

  * `code (str)`: 4-digit code

**Returns**

  * `str | None`: The corresponding description or `None` if the code is invalid or non-existent.

**Example**

```python
>>> from brutils import legal_nature
>>> legal_nature.get_description("2062")
'Sociedade Empresária Limitada'
>>> legal_nature.get_description("101-5")
'Órgão Público do Poder Executivo Federal'
>>> legal_nature.get_description("0000")
None
```

### list_all_legal_nature

> **Deprecated**: it still works, but use
> [get_legal_natures](#get_legal_natures) in new code.

Returns a copy of the complete dictionary `{code: description}`.

**Returns**

  * `dict[str, str]`: Mapping of all codes to their descriptions.

**Example**

```python
>>> from brutils import legal_nature
>>> data = legal_nature.list_all()
>>> len(data) > 0
True
>>> data["2062"]
'Sociedade Empresária Limitada'
```

### format_legal_nature

Formats a Brazilian legal nature code.

Args:

- code (str or int): The code.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_legal_nature
>>> format_legal_nature("2062")
'206-2'
```

### parse_legal_nature

Removes the formatting characters of a legal nature code and returns only the
digits.

Args:

- code (str or int): The code.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_legal_nature
>>> parse_legal_nature("206-2")
'2062'
```

### get_legal_nature

Looks up a Brazilian legal nature code.

A code no longer in force has "legacy" True and, in "current_code", the one
that replaced it.

Args:

- code (str or int): The code.

Returns:

- LegalNature or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_legal_nature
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
```

### get_legal_natures_by_category

Gets every Brazilian legal nature of a CONCLA category.

Args:

- category (str or int): The category, from 1 to 5.
- include_legacy (bool, optional): Whether to include the codes no longer in
  force. Defaults to False.

Returns:

- list[LegalNature]: The list, empty if nothing is found.

Example:

```python
>>> from brutils import get_legal_natures_by_category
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
```

### generate_legal_nature

Generates a random valid Brazilian legal nature code.

Returns:

- str: A valid random value.

Example:

```python
>>> from brutils import generate_legal_nature
>>> generate_legal_nature()
"2062"
```

### get_legal_natures

Gets every Brazilian legal nature.

Args:

- include_legacy (bool, optional): Whether to include the codes no longer in
  force. Defaults to False.

Returns:

- dict[str, str]: The description of each code.

Example:

```python
>>> from brutils import get_legal_natures
>>> get_legal_natures()["2062"]
'Sociedade Empresária Limitada'
>>> len(get_legal_natures())
92
>>> len(get_legal_natures(include_legacy=True))
100
```

## CBO

### format_cbo

Formats a CBO code with the mask `NNNN-NN`.

Args:

- cbo (str or int): The CBO code.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_cbo
>>> format_cbo("212405")
'2124-05'
```

### parse_cbo

Removes the formatting characters of a CBO code and returns only the digits.

Args:

- cbo (str or int): The CBO code.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cbo
>>> parse_cbo("2124-05")
'212405'
```

### is_valid_cbo

Checks whether a CBO code exists in the official CBO 2002 table.

Args:

- cbo (str or int): The CBO code.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cbo
>>> is_valid_cbo("2124-05")
True
>>> is_valid_cbo("0000-00")
False
```

### get_cbo

Looks up a CBO code in the official CBO 2002 table.

Args:

- cbo (str or int): The CBO code.

Returns:

- Cbo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_cbo
>>> get_cbo("2124-05")
{'code': '212405',
 'description': 'Analista de desenvolvimento de sistemas'}
```

## CEST

### format_cest

Formats a CEST as `NN.NNN.NN`.

Args:

- cest (str or int): The CEST.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_cest
>>> format_cest("0100100")
'01.001.00'
```

### parse_cest

Removes the formatting characters of a CEST and returns only the digits.

Args:

- cest (str or int): The CEST.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cest
>>> parse_cest("01.001.00")
'0100100'
```

### is_valid_cest

Checks whether a CEST is in force.

Args:

- cest (str or int): The CEST.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cest
>>> is_valid_cest("01.001.00")
True
>>> is_valid_cest("99.999.99")
False
```

### get_cest

Looks up a CEST in Convênio ICMS 142/18.

Args:

- cest (str or int): The CEST.

Returns:

- Cest or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_cest
>>> get_cest("05.001.00")
{'code': '0500100', 'description': 'Cimento', 'segment': 'Cimentos'}
```

## CFOP

### format_cfop

Formats a CFOP code with the mask `N.NNN`.

Args:

- cfop (str or int): The CFOP code.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_cfop
>>> format_cfop("5102")
'5.102'
```

### parse_cfop

Removes the formatting characters of a CFOP code and returns only the digits.

Args:

- cfop (str or int): The CFOP code.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cfop
>>> parse_cfop("5.102")
'5102'
```

### is_valid_cfop

Checks whether a CFOP code exists in the official table.

Args:

- cfop (str or int): The CFOP code.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cfop
>>> is_valid_cfop("5.102")
True
>>> is_valid_cfop("5.100")
False
```

### get_cfop

Looks up a CFOP code in the official table.

Args:

- cfop (str or int): The CFOP code.

Returns:

- Cfop or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_cfop
>>> get_cfop("5.102")
{'code': '5102',
 'description': 'Venda de mercadoria adquirida ou recebida de '
                'terceiros, ou qualquer venda de mercadoria '
                'efetuada pelo MEI com exceção das saídas '
                'classificadas nos códigos 5.501, 5.502, 5.504 e '
                '5.505'}
```

## CID-10

### format_cid10

Formats a CID-10 code.

Args:

- cid10 (str): The CID-10 code.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_cid10
>>> format_cid10("A000")
'A00.0'
```

### parse_cid10

Removes the formatting of a CID-10 code.

Args:

- cid10 (str): The CID-10 code.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cid10
>>> parse_cid10("A00.0")
'A000'
```

### is_valid_cid10

Checks whether a CID-10 code exists in the official DATASUS tables.

Args:

- cid10 (str): The CID-10 code.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cid10
>>> is_valid_cid10("A00.0")
True
>>> is_valid_cid10("A00.5")
False
```

### get_cid10

Looks up a CID-10 code and returns its official description.

Args:

- cid10 (str): The CID-10 code.

Returns:

- Cid10 or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_cid10
>>> get_cid10("A00.0")
{'code': 'A000',
 'description': 'Cólera devida a Vibrio cholerae 01, biótipo '
                'cholerae'}
```

## CNAE

### format_cnae

Formats a CNAE subclass code.

Args:

- cnae (str or int): The CNAE subclass code.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_cnae
>>> format_cnae("6201501")
'6201-5/01'
```

### parse_cnae

Removes the formatting characters of a CNAE code and returns only the digits.

Args:

- cnae (str or int): The CNAE subclass code.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_cnae
>>> parse_cnae("6201-5/01")
'6201501'
```

### is_valid_cnae

Checks whether a CNAE subclass code exists in the official CNAE-Subclasses 2.3
table.

Args:

- cnae (str or int): The CNAE subclass code.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cnae
>>> is_valid_cnae("6201-5/01")
True
>>> is_valid_cnae("6201-5/99")
False
```

### get_cnae

Looks up a CNAE subclass code in the official CNAE-Subclasses 2.3 table.

Args:

- cnae (str or int): The CNAE subclass code.

Returns:

- Cnae or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_cnae
>>> get_cnae("6201-5/01")
{'code': '6201501',
 'description': 'DESENVOLVIMENTO DE PROGRAMAS DE COMPUTADOR SOB '
                'ENCOMENDA'}
```

## NBS

### format_nbs

Formats an NBS code.

Args:

- nbs (str or int): The NBS code.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_nbs
>>> format_nbs("101011100")
'1.0101.11.00'
```

### parse_nbs

Removes the formatting characters of an NBS code and returns only the digits.

Args:

- nbs (str or int): The NBS code.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_nbs
>>> parse_nbs("1.0101.11.00")
'101011100'
```

### is_valid_nbs

Checks whether an NBS code exists in the official NBS 2.0 table.

Args:

- nbs (str or int): The NBS code.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_nbs
>>> is_valid_nbs("1.0101.11.00")
True
>>> is_valid_nbs("9.9999.99.99")
False
```

### get_nbs

Looks up an NBS code in the official NBS 2.0 table.

Args:

- nbs (str or int): The NBS code.

Returns:

- Nbs or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_nbs
>>> get_nbs("1.0101.12.00")
{'code': '101011200',
 'description': 'Serviços de construção de edificações '
                'residenciais com mais de dois pavimentos'}
```

## NCM

### format_ncm

Formats an NCM code.

Args:

- ncm (str or int): The NCM code.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_ncm
>>> format_ncm("84713012")
'8471.30.12'
```

### parse_ncm

Removes the formatting characters of an NCM code and returns only the digits.

Args:

- ncm (str or int): The NCM code.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_ncm
>>> parse_ncm("8471.30.12")
'84713012'
```

### is_valid_ncm

Checks whether an NCM code exists in the official table.

Args:

- ncm (str or int): The NCM code.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_ncm
>>> is_valid_ncm("8471.30.12")
True
>>> is_valid_ncm("9999.99.99")
False
```

## Service List

### is_valid_service_item

Checks whether a value is a subitem in force of the LC 116/2003 service list.

Args:

- service_item (str or int): The service list item, such as "1.01".

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_service_item
>>> is_valid_service_item("1.01")
True
>>> is_valid_service_item("1.99")
False
```

### get_service_item

Looks up a subitem of the LC 116/2003 service list.

Args:

- service_item (str or int): The service list item, such as "1.01".

Returns:

- ServiceItem or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_service_item
>>> get_service_item("1.01")
{'code': '1.01',
 'description': 'Análise e desenvolvimento de sistemas.'}
```

## RENAVAM

### is_valid_renavam

Validates whether the verification digit of the given RENAVAM
matches its first 10 digits. This function does not check if the vehicle exists;
it only validates the string format and the verification digit.

Arguments:

- renavam (str): The RENAVAM to be validated, a string of 11 digits.

Returns:

- bool: True if RENAVAM is valid,  
  False otherwise.

Example:

```python
>>> from brutils import is_valid_renavam
>>> is_valid_renavam("86769597308")
True
>>> is_valid_renavam("12345678901")
False
```

### generate_renavam

Generates a valid random RENAVAM number.

Returns:

- str: A valid random value.

Example:

```python
>>> from brutils import generate_renavam
>>> generate_renavam()
"72028649661"
```

## cClassTrib

### is_valid_class_trib

Checks whether a cClassTrib code exists in the official table, optionally
together with its CST-IBS/CBS.

Args:

- class_trib (str or int): The cClassTrib code.
- cst (str or int, optional): The CST-IBS/CBS the code must belong to. Any CST
  is accepted when it is not given, and None is invalid.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_class_trib
>>> is_valid_class_trib("200001")
True
>>> is_valid_class_trib("200001", cst="000")
False
```

### get_class_trib

Looks up a cClassTrib code in the official table.

Args:

- class_trib (str or int): The cClassTrib code.

Returns:

- ClassTrib or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_class_trib
>>> get_class_trib("410999")
{'code': '410999',
 'cst': '410',
 'name': 'Operações não onerosas sem previsão de tributação, não '
         'especificadas anteriormente',
 'description': 'Operações não onerosas sem previsão de '
                'tributação, não especificadas anteriormente, '
                'observado o art. 4º da Lei Complementar nº 214, '
                'de 2025.'}
```

## CSOSN

### is_valid_csosn

Checks whether a CSOSN code is valid.

Args:

- csosn (str or int): The CSOSN code.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_csosn
>>> is_valid_csosn("101")
True
>>> is_valid_csosn("104")
False
```

## CST

### is_valid_cst

Checks whether a CST code is valid for a given tax.

Args:

- cst (str or int): The CST code.
- tax (str, optional): "icms", "ipi", "pis" or "cofins". Accepts the codes of
  any of them by default.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cst
>>> is_valid_cst("110")
True
>>> is_valid_cst("49", tax="icms")
False
```

## CST IBS/CBS

### is_valid_cst_ibs_cbs

Checks whether a CST-IBS/CBS code exists in the official table.

Args:

- cst (str or int): The CST-IBS/CBS code.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_cst_ibs_cbs
>>> is_valid_cst_ibs_cbs("410")
True
>>> is_valid_cst_ibs_cbs("999")
False
```

### get_cst_ibs_cbs

Looks up a CST-IBS/CBS code in the official table.

Args:

- cst (str or int): The CST-IBS/CBS code.

Returns:

- CstIbsCbs or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_cst_ibs_cbs
>>> get_cst_ibs_cbs("410")
{'code': '410', 'description': 'Imunidade e não incidência'}
```

## NF-e Access Key

### format_nfe_key

Formats a DF-e (Documento Fiscal eletrônico) access key (chave de acesso) into
groups of 4 characters separated by spaces.

Args:

- nfe_key (str): The access key.
- pad (bool, optional): Whether to add the zeros missing on the left. Defaults
  to False.

Returns:

- str: The formatted value, "" if there is nothing to format.

Example:

```python
>>> from brutils import format_nfe_key
>>> format_nfe_key("35170458716523000119550010000000121000123458")
'3517 0458 7165 2300 0119 5500 1000 0000 1210 0012 3458'
```

### parse_nfe_key

Removes the formatting characters of a DF-e (Documento Fiscal eletrônico)
access key (chave de acesso) and returns the characters of the key.

Args:

- nfe_key (str or int): The access key.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_nfe_key
>>> parse_nfe_key("NFe35170458716523000119550010000000121000123458")
'35170458716523000119550010000000121000123458'
```

### is_valid_nfe_key

Checks whether a DF-e (Documento Fiscal eletrônico) access key (chave de
acesso) is valid.

Accepts the keys of NF-e, NFC-e, CT-e, CT-e OS, MDF-e, BP-e, GTV-e, NF3e and
NFCom.

Args:

- nfe_key (str): The access key.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_nfe_key
>>> is_valid_nfe_key("35170458716523000119550010000000121000123458")
True
>>> is_valid_nfe_key("35170458716523000119550010000000121000123459")
False
```

### get_nfe_key_info

Splits a DF-e (Documento Fiscal eletrônico) access key (chave de acesso) into
its fields.

Args:

- nfe_key (str): The access key.

Returns:

- NfeKeyInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_nfe_key_info
>>> get_nfe_key_info("35170458716523000119550010000000121000123458")
{'state_code': 'SP',
 'year': 2017,
 'month': 4,
 'tax_id': '58716523000119',
 'model': '55',
 'series': 1,
 'number': 12,
 'emission_type': 1,
 'code': '00012345',
 'check_digit': 8}
```

## NFS-e Access Key

### parse_nfse_key

Removes the formatting characters of a national NFS-e access key (chave de
acesso).

Args:

- nfse_key (str or int): The access key.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_nfse_key
>>> parse_nfse_key(
...     "NFS35503082258716523000119000000000001226011357924683",
... )
'35503082258716523000119000000000001226011357924683'
```

### is_valid_nfse_key

Checks whether a national NFS-e access key (chave de acesso) is valid.

Args:

- nfse_key (str): The access key.

Returns:

- bool: True if it is valid, False otherwise.

Example:

```python
>>> from brutils import is_valid_nfse_key
>>> is_valid_nfse_key(
...     "35503082258716523000119000000000001226011357924683",
... )
True
>>> is_valid_nfse_key(
...     "35503082258716523000119000000000001226011357924684",
... )
False
```

### get_nfse_key_info

Splits a national NFS-e access key (chave de acesso) into its fields.

Args:

- nfse_key (str): The access key.

Returns:

- NfseKeyInfo or None: The data, or None if the value is invalid or not found.

Example:

```python
>>> from brutils import get_nfse_key_info
>>> get_nfse_key_info(
...     "35503082258716523000119000000000001226011357924683",
... )
{'municipality_code': '3550308',
 'state_code': 'SP',
 'generator_environment': 2,
 'tax_id_type': 'cnpj',
 'tax_id': '58716523000119',
 'number': 12,
 'year': 2026,
 'month': 1,
 'code': '135792468',
 'check_digit': 3}
```

## Passport

### is_valid_passport

Checks if a Brazilian passport number is valid.

To be considered valid, the input must be a string containing exactly two alphabetical characters followed by exactly six numerical digits.

This function does not verify is the input is a real passport number, as there are no checksums for the Brazilian passport.

Args:
- passport (str): The string containing the passport number to be checked.

Returns:
- bool: True if the passport number is valid (2 letters followed by 6 digits). False otherwise.

Example: 
```python
>>> from brutils import is_valid_passport
>>> is_valid_passport("Ab123456")
True
>>> is_valid_passport("12345678")
False
>>> is_valid_passport("DC-221345")
False
```
### format_passport

Formats a Brazilian passport number for display. 

This function takes a string representing a valid passport number and returns it formatted (uppercase, without symbols).

Args:
- passport (str | None): A Brazilian passport number (lower or uppercase, possibly including symbols)

Returns:
- str: The formatted passport number (uppercase, without symbols) or None if the input is invalid

Example:
```python
>>> format_passport("Ab123456")
AB123456
>>> format_passport("Ab-123456")
AB123456
>>> format_passport("111111")
None
```

### remove_symbols_passport

Removes symbols ('-', '.', and whitespaces) from a passport number.

This function takes a passport number string as input and removes all occurrences of
the '.', '-', and whitespace characters from it.

Args:
- passport (str): The string containing a passport number 

Returns:
- str: The passport numbers with dashes (-), dots (.), and whitespaces ( ) removed.

Example:
```python 
>>> remove_symbols_passport("Ab123456")
Ab123456
>>> remove_symbols_passport("Ab-123456")
Ab123456
>>> remove_symbols_passport("Ab -. 123456")
Ab123456
```

### generate_passport

Generate a random valid Brazilian passport number string.

This function generates a random Brazilian passport number string.

Returns:
- str: A random valid passport number string.

Example:
```python 
>>> generate()
"RY393097"
>>> generate()
"ZS840088"
```

### parse_passport

Removes non-alphanumeric characters from a passport number, converts it to
uppercase and caps it at 8 characters.

Args:

- passport (str): The passport number.

Returns:

- str: The value without formatting, "" if there is nothing left.

Example:

```python
>>> from brutils import parse_passport
>>> parse_passport("ab-123.456")
'AB123456'
```

# Feature Request and Bug Report

If you want to suggest new features or report bugs, simply create
a new [issue][github-issues], and we will respond to you there!

(To learn more about GitHub issues, check out the [official GitHub documentation][github-issues-doc]).

# Questions? Ideas?

Questions on how to use the library? New ideas for the project?
Want to share something with us? Feel free to start a thread in our
[Discussions][github-discussions], and we'll interact with you there!

(To learn more about GitHub discussions, refer to the
[official GitHub documentation][github-discussions-doc]).

# Code Contribution

Your collaboration is always very welcome! We've prepared the [CONTRIBUTING.md][contributing] file
to assist you in getting started. There, you'll find all the information you need to contribute to
the project. Please, don't hesitate to ask us using [GitHub Discussions][github-discussions] if
you encounter any difficulties or have any questions. Every bit of help counts!

Let's build it together 🚀🚀

[contributing]: CONTRIBUTING_EN.md
[github-discussions-doc]: https://docs.github.com/en/discussions
[github-discussions]: https://github.com/brazilian-utils/brutils-python/discussions
[github-issues-doc]: https://docs.github.com/en/issues/tracking-your-work-with-issues/creating-an-issue
[github-issues]: https://github.com/brazilian-utils/brutils-python/issues

## ❤️ Contributors

<a href="https://github.com/brazilian-utils/brutils-python/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=brazilian-utils/brutils-python" />
</a></br></br>

_Made with [contrib.rocks](https://contrib.rocks)._
