![Logo do Brazilian Utils](https://github.com/brazilian-utils/brand/raw/main/github-hero/github-hero-python.png)

<div align="center">

<p>Biblioteca de utilitários projetada para validar, gerar e manipular dados de acordo com as particularidades do Brasil</p>

[![GitHub License](https://img.shields.io/github/license/brazilian-utils/python?color=blue)](https://opensource.org/license/mit)
[![Package version](https://shields.io/pypi/v/brutils)](https://pypi.org/project/brutils/)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/brutils)](https://pypi.org/project/brutils/)
[![PyPI - Status](https://img.shields.io/pypi/status/brutils)](https://pypi.org/project/brutils/)
[![Downloads per Month](https://shields.io/pypi/dm/brutils)](https://pypistats.org/packages/brutils)

[![run-tests](https://github.com/brazilian-utils/python/actions/workflows/run-tests.yml/badge.svg)](https://github.com/brazilian-utils/python/actions/workflows/run-tests.yml)
[![check-lint](https://github.com/brazilian-utils/python/actions/workflows/check-lint.yml/badge.svg)](https://github.com/brazilian-utils/python/actions/workflows/check-lint.yml)
[![codecov](https://codecov.io/gh/brazilian-utils/python/branch/main/graph/badge.svg)](https://codecov.io/gh/brazilian-utils/python)

### [Looking for the english version?](README_EN.md)

</div>

# Introdução

Brazilian Utils é uma biblioteca com foco na resolução de problemas que enfrentamos diariamente no
desenvolvimento de aplicações para o business Brasileiro.

- [Instalação](#instalação)
- [Utilização](#utilização)
- [Utilitários](#utilitários)
- [Novos Utilitários e Reportar Bugs](#novos-utilitários-e-reportar-bugs)
- [Dúvidas? Ideias?](#dúvidas-ideias)
- [Contribuindo com o Código do Projeto](#contribuindo-com-o-código-do-projeto)

# Instalação

```bash
pip install brutils
```

# Utilização

Para usar um de nossos utilitários, basta importar a função necessária, como no exemplo abaixo:

```python
>>> from brutils import is_valid_cpf
>>> is_valid_cpf('00011122233')
False
```

# Utilitários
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
- [Telefone](#telefone)
  - [is\_valid\_phone](#is_valid_phone)
  - [format\_phone](#format_phone)
  - [remove\_symbols\_phone](#remove_symbols_phone)
  - [remove\_international\_dialing\_code](#remove_international_dialing_code)
  - [generate\_phone](#generate_phone)
  - [parse_phone](#parse_phone)
  - [is_valid_landline_phone](#is_valid_landline_phone)
  - [is_valid_mobile_phone](#is_valid_mobile_phone)
  - [is_valid_service_phone](#is_valid_service_phone)
- [Chave Pix](#chave-pix)
  - [is_valid_pix_key](#is_valid_pix_key)
  - [get_pix_key_info](#get_pix_key_info)
- [Pix Copia e Cola](#pix-copia-e-cola)
  - [generate_pix_payload](#generate_pix_payload)
  - [is_valid_pix_payload](#is_valid_pix_payload)
  - [get_pix_payload_info](#get_pix_payload_info)
- [Email](#email)
  - [is\_valid\_email](#is_valid_email)
- [Número](#número)
  - [convert_number_to_words](#convert_number_to_words)
- [Texto](#texto)
  - [capitalize](#capitalize)
  - [remove_accents](#remove_accents)
- [Data](#date)
  - [convert\_date\_to_text](#convert_date_to_text)
  - [convert_date_to_words](#convert_date_to_words)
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
- [Certidão de Registro Civil](#certidão-de-registro-civil)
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
- [Inscrição Estadual](#inscrição-estadual)
  - [is_valid_ie](#is_valid_ie)
- [Registro Profissional](#registro-profissional)
  - [is_valid_registro_profissional](#is_valid_registro_profissional)
- [SUFRAMA](#suframa)
  - [format_suframa](#format_suframa)
  - [parse_suframa](#parse_suframa)
  - [is_valid_suframa](#is_valid_suframa)
  - [generate_suframa](#generate_suframa)
- [Placa de Carro](#placa-de-carro)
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
- [Chassi](#chassi)
  - [is_valid_vin](#is_valid_vin)
- [PIS](#pis)
  - [is\_valid\_pis](#is_valid_pis)
  - [format\_pis](#format_pis)
  - [remove\_symbols\_pis](#remove_symbols_pis)
  - [generate\_pis](#generate_pis)
  - [parse_pis](#parse_pis)
- [Processo Jurídico](#processo-jurídico)
  - [is\_valid\_legal\_process](#is_valid_legal_process)
  - [format\_legal\_process](#format_legal_process)
  - [remove\_symbols\_legal\_process](#remove_symbols_legal_process)
  - [generate\_legal\_process](#generate_legal_process)
  - [parse_legal_process](#parse_legal_process)
  - [get_legal_process_info](#get_legal_process_info)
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
- [Chave de NF-e](#chave-de-nf-e)
  - [format_nfe_key](#format_nfe_key)
  - [parse_nfe_key](#parse_nfe_key)
  - [is_valid_nfe_key](#is_valid_nfe_key)
  - [get_nfe_key_info](#get_nfe_key_info)
- [Chave de NFS-e](#chave-de-nfs-e)
  - [parse_nfse_key](#parse_nfse_key)
  - [is_valid_nfse_key](#is_valid_nfse_key)
  - [get_nfse_key_info](#get_nfse_key_info)
- [Titulo Eleitoral](#titulo-eleitoral)
  - [is\_valid\_voter\_id](#is_valid_voter_id)
  - [format\_voter\_id](#format_voter_id)
  - [generate\_voter\_id](#generate_voter_id)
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
- [DDD](#ddd)
  - [get_area_code_info](#get_area_code_info)
  - [get_area_codes_by_state](#get_area_codes_by_state)
  - [get_area_code_by_municipality_code](#get_area_code_by_municipality_code)
- [Feriados](#feriados)
  - [is_holiday](#is_holiday)
  - [get_holidays](#get_holidays)
  - [is_business_day](#is_business_day)
  - [add_business_days](#add_business_days)
  - [sub_business_days](#sub_business_days)
  - [difference_in_business_days](#difference_in_business_days)
- [Monetário](#monetário)
  - [format\_currency](#format_currency)
  - [convert\_real\_to\_text](#convert_real_to_text)
  - [parse_currency](#parse_currency)
  - [convert_currency_to_words](#convert_currency_to_words)
- [Boleto](#boleto)
  - [format_boleto](#format_boleto)
  - [parse_boleto](#parse_boleto)
  - [is_valid_boleto](#is_valid_boleto)
  - [get_boleto_info](#get_boleto_info)
  - [generate_boleto](#generate_boleto)
- [Banco](#banco)
  - [get_banks](#get_banks)
  - [get_bank_by_code](#get_bank_by_code)
  - [get_bank_by_ispb](#get_bank_by_ispb)
- [Conta Bancária](#conta-bancária)
  - [is_valid_bank_account](#is_valid_bank_account)
- [Cartão de Crédito](#cartão-de-crédito)
  - [is_valid_credit_card](#is_valid_credit_card)
- [IBAN](#iban)
  - [format_iban](#format_iban)
  - [parse_iban](#parse_iban)
  - [is_valid_iban](#is_valid_iban)
  - [get_iban_info](#get_iban_info)
- [Natureza Jurídica](#natureza-jurídica)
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
- [Lista de Serviços](#lista-de-serviços)
  - [is_valid_service_item](#is_valid_service_item)
  - [get_service_item](#get_service_item)
- [Passaporte](#passaporte)
  - [is_valid_passport](#is_valid_passport)
  - [format_passport](#format_passport)
  - [remove_symbols_passport](#remove_symbols_passport)
  - [generate_passport](#generate_passport)
  - [parse_passport](#parse_passport)

## CPF

### is_valid_cpf

Retorna se os dígitos de verificação do CPF fornecido
correspondem ao seu número base. Esta função não verifica a existência do CPF;
ela apenas valida o formato da string.

Argumentos:

- cpf (str): O CPF a ser validado, uma string de 11 dígitos

Retorna:

- bool: Verdadeiro se os dígitos de verificação corresponderem ao número base,
          Falso caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cpf
>>> is_valid_cpf("82178537464")
True
>>> is_valid_cpf('00011122233')
False
```

### format_cpf

Formata um CPF (Cadastro de Pessoa Física brasileiro) para exibição visual.
Esta função recebe uma string de CPF contendo apenas números como entrada e
adiciona símbolos de formatação padrão para exibição.

Argumentos:

- cpf (str): Uma string de CPF contendo apenas números.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.
- obfuscate (bool, opcional): Se deve esconder dígitos com "*". O padrão é
  False.

Retorna:

- str: O CPF formatado com símbolos visuais se for válido,
         None se não for válido.

Exemplo:

```python
>>> from brutils import format_cpf
>>> format_cpf('82178537464')
'821.785.374-64'
>>> format_cpf("55550207753")
'555.502.077-53'
```

### remove_symbols_cpf

Remove símbolos específicos de uma string de CPF (Cadastro de Pessoa Física
brasileiro). Esta função recebe como entrada uma string de CPF e remove todas as
ocorrências dos caracteres '.', '-' dela.

Argumentos:

- cpf (str): A string de CPF contendo os símbolos a serem removidos.

Retorna:

- str: Uma nova string com os símbolos especificados removidos.

Exemplo:

```python
>>> from brutils import remove_symbols_cpf
>>> remove_symbols_cpf('000.111.222-33')
'00011122233'
```

### generate_cpf

Gerar uma string de dígitos de CPF válida aleatória.

Argumentos:

- uf (str, opcional): A sigla do estado do CPF. Qualquer um por padrão.

Retorna:

- str: Um CPF válido gerado aleatoriamente.

Exemplo:

```python
>>> from brutils import generate_cpf
>>> generate_cpf()
'17433964657'
>>> generate_cpf()
"10895948109"
```

### parse_cpf

Remove os caracteres de formatação de um CPF e retorna só os dígitos.

Argumentos:

- cpf (str ou int): O CPF.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cpf
>>> parse_cpf("821.785.374-64")
'82178537464'
```

### get_cpf_info

Lê os campos de um CPF, incluindo a região fiscal.

Argumentos:

- cpf (str): O CPF.

Retorna:

- CpfInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Verifica se os dígitos de verificação do CNPJ (Cadastro Nacional da Pessoa
Jurídica) fornecido correspondem ao seu número base. A entrada deve ser uma
string de 14 caracteres, permitindo dígitos e letras maiúsculas nas 12
primeiras posições e dígitos nas 2 últimas. Esta função não verifica a
existência do CNPJ; ela só valida o formato da string.

Argumentos:

- cnpj (str): O CNPJ a ser validado.
- version (int, opcional): 1 para aceitar só o CNPJ numérico, 2 para aceitar
  também o alfanumérico. Com ele são aceitos espaços, pontos, hífens e barras
  entre os grupos.

Retorna:

- bool: True se os dígitos de verificação corresponderem ao número base,
        False caso contrário.

Exemplo:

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

Formata uma string de CNPJ (Cadastro Nacional da Pessoa Jurídica) para exibição
visual.
Esta função recebe uma string de CNPJ como entrada, valida seu formato e a
formata com símbolos visuais padrão para fins de exibição.

Argumentos:

- cnpj (str): A string de CNPJ a ser formatada para exibição.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.
- obfuscate (bool, opcional): Se deve esconder dígitos com "*". O padrão é
  False.

Retorna:

- str: O CNPJ formatado com símbolos visuais se for válido, None se não for válido.

Exemplo:

```python
>>> from brutils import format_cnpj
>>> format_cnpj("03560714000142")
'03.560.714/0001-42'
>>> format_cnpj("98765432100100")
None
```

### remove_symbols_cnpj

Remove símbolos específicos de uma string de CNPJ (Cadastro Nacional da Pessoa
Jurídica).
Esta função recebe uma string de CNPJ como entrada e remove todas as
ocorrências dos caracteres '.', '/' e '-' dela.

Argumentos:

- cnpj (str): A string de CNPJ que contém os símbolos a serem removidos.

Retorna:

- str: Uma nova string com os símbolos especificados removidos.

Exemplo:

```python
>>> from brutils import remove_symbols_cnpj
>>> remove_symbols_cnpj('00.111.222/0001-00')
'00111222000100'
```

### generate_cnpj

Gera uma string de CNPJ válida aleatória. Um número de filial opcional pode ser
fornecido; o padrão é 1. Use `alphanumeric=True` para gerar um CNPJ cujas 12
primeiras posições podem conter dígitos e letras maiúsculas.

Argumentos:

- branch (int | str): Um número de filial opcional a ser incluído no CNPJ.
  Valores de filial alfanuméricos são aceitos apenas com
  `alphanumeric=True`.
- alphanumeric (bool): Define se o CNPJ gerado deve ser alfanumérico.

Retorna:

- str: Um CNPJ válido gerado aleatoriamente.

Exemplo:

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
# CNPJ inválido para exemplos de validação:
"NX9K79E2CD3400"
```

### parse_cnpj

Remove os caracteres de formatação do CNPJ e retorna os dígitos, ou as letras e
os dígitos em maiúsculas (versão 2).

Argumentos:

- cnpj (str ou int): O CNPJ.
- version (int, opcional): 1 (padrão) para o CNPJ numérico, 2 para aceitar
  também o alfanumérico.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cnpj
>>> parse_cnpj("03.560.714/0001-42")
'03560714000142'
>>> parse_cnpj("12.abc.345/01de-35", version=2)
'12ABC34501DE35'
```

### get_cnpj_info

Lê a raiz, a filial e os dígitos verificadores de um CNPJ.

Argumentos:

- cnpj (str): O CNPJ.
- version (int, opcional): 1 (padrão) para o CNPJ numérico, 2 para aceitar
  também o alfanumérico.

Retorna:

- CnpjInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Verifica se um CEP (Código de Endereçamento Postal) brasileiro é válido.
Para que um CEP seja considerado válido, a entrada deve ser uma string contendo
exatamente 8 dígitos. Esta função não verifica se o CEP é um CEP real, pois
valida apenas o formato da string.

Argumentos:

- cep (str): A string contendo o CEP a ser verificado.

Retorno:

- bool: True se o CEP for válido (8 dígitos), False caso contrário.

Exemplo:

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

Formata um CEP (Código de Endereçamento Postal) brasileiro em um formato padrão.
Esta função recebe um CEP como entrada e, se for um CEP válido com 8 dígitos,
o formata no padrão "12345-678".

Argumentos:

- cep (str): O CEP (Código de Endereçamento Postal) de entrada a ser
              formatado.
- pad (bool, opcional): Se deve completar com zeros à esquerda. Nesse caso o CEP
  não é validado. O padrão é False.

Retorna:

- str: O CEP formatado no formato "12345-678" se for válido, None se não for
        válido.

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

Remove símbolos específicos de um CEP (Código de Endereçamento Postal)
fornecido. Esta função recebe um CEP como entrada e remove todas as ocorrências
dos caracteres '.' e '-' dele.

Argumentos:

- cep (str): O CEP (Código de Endereçamento Postal) de entrada que contém os
               símbolos a serem removidos.

Retorna:

- str: Uma nova string com os símbolos especificados removidos.

Exemplo:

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

Gera um número de CEP (Código de Endereçamento Postal) aleatório de 8 dígitos
como uma string.

Retorna:

- str: Um número de 8 dígitos gerado aleatoriamente.

Exemplo:

```python
>>> from brutils import generate_cep
>>> generate_cep()
'77520503'
>>> generate_cep()
'29641407'
```

### get_address_from_cep

> **Obsoleta**: continua funcionando, mas em código novo use
> [get_address_info_by_cep](#get_address_info_by_cep).

Busca as informações de endereço a partir de um CEP (Código de Endereçamento Postal) utilizando a API da ViaCEP.

Argumentos:

- cep (str): O CEP a ser utilizado na busca.
- raise_exceptions (bool, opcional): Se deve gerar exceções quando o CEP for inválido ou não for encontrado. O padrão é False.

Retorna:

- Address | None: Um objeto Address (TypedDict) contendo as informações de endereço se o CEP for encontrado, caso contrário, None.

Exemplo:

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

> **Obsoleta**: continua funcionando, mas em código novo use
> [get_cep_info_by_address](#get_cep_info_by_address).

Busca o CEP e outras informações a partir de um endereço utilizando a API da ViaCEP.

Argumentos:

- federal_unit (str): Abreviação de duas letras do estado brasileiro.
- city (str): Nome da cidade.
- street (str): Nome (ou substring) da rua.
- raise_exceptions (bool, opcional): Se deve gerar exceções quando o endereço é inválido ou não foi encontrado. O padrão é False.

Retorna:

- list[Address] | None: Uma lista de objetos Address (TypedDict) contendo as informações de endereço se o endereço for encontrado, None caso contrário.

Exemplo:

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

Remove os caracteres de formatação de um CEP e retorna só os dígitos.

Argumentos:

- cep (str ou int): O CEP.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cep
>>> parse_cep("01310-200")
'01310200'
```

### get_address_info_by_cep

Busca o endereço de um CEP em vários serviços ao mesmo tempo e retorna a
primeira resposta. Usa a rede.

Argumentos:

- cep (str ou int): O CEP, com ou sem símbolos.
- providers (list[str], opcional): Os serviços a consultar: "viacep", "widenet"
  e "brasilapi". O padrão é ViaCEP e BrasilAPI.
- timeout_ms (int ou float, opcional): O tempo máximo de espera, em
  milissegundos. Por padrão não há limite.

Retorna:

- AddressInfo: O endereço, com o CEP só em dígitos.

Exceções:

- InvalidCEP: Se o CEP não tiver 8 dígitos.
- ValueError: Se não houver serviço conhecido na lista ou o tempo não for um
  número positivo.
- CEPNotFound: Se o CEP não existir.
- CEPServiceError: Se todos os serviços falharem ou o tempo acabar.

Exemplo:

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

Consulta todos os CEPs de um logradouro na ViaCEP. Usa a rede.

Argumentos:

- federal_unit (str): A sigla do estado.
- city (str): O nome da cidade, com pelo menos 3 caracteres.
- street (str): O nome do logradouro, ou parte dele, com pelo menos 3
  caracteres.

Retorna:

- list[CepAddressInfo]: Os registros como a ViaCEP retorna.

Exceções:

- ValueError: Se o estado, a cidade ou o logradouro for inválido.
- CEPNotFound: Se não houver CEP para o endereço.
- CEPServiceError: Se a ViaCEP responder com erro.
- URLError: Se a conexão falhar.

Exemplo:

```python
>>> from brutils import get_cep_info_by_address
>>> addresses = get_cep_info_by_address(
...     "SP", "São Paulo", "Avenida Paulista"
... )
>>> addresses[0]["cep"]
'01311-000'
```

## Telefone

### is_valid_phone

Retorna se um número de telefone brasileiro é válido conforme o formato da string.
Não verifica se o número realmente existe.
```

is_valid_phone(phone_number, type)

```

Argumentos:

- phone_number (str):
  - o número de telefone a ser validado
  - apenas dígitos, sem símbolos
  - sem o código do país
  - deve incluir o número de DDD com dois dígitos
  - exemplo: '+55 48 9999 9999' deve ser utilizado como '4899999999'
  - obrigatório

- type (str):
  - 'mobile' para validar apenas números de celular
  - 'landline' para validar apenas números de telefone fixo
  - caso não especificado, valida para um para o outro.
  - opcional

- accept (list[str]):
  - os tipos aceitos: 'mobile', 'landline' e 'service' (0800, 4004, 190...)
  - substitui o parâmetro type
  - opcional

- version (int):
  - 1, ou 2 para recusar os números de satélite, que começam com 700
  - com accept ou version, são aceitos símbolos e o código do país, e o DDD deve
    existir
  - opcional

Retorna:

- bool: True se o número é válido, False caso contrário.

Exemplo:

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

Formata um número de telefone para exibição visual. Esta função recebe uma string representando um número de telefone contendo apenas números como entrada e adiciona símbolos de formatação padrão para exibição.

Argumentos:

- phone (str ou int): O número de telefone.
- mask (str, opcional): "sn" para o número sem o DDD, "nanp" para o DDD entre
  parênteses, "international", "e164", "service" (0800, 4004, 190...) ou "auto",
  que escolhe pelo valor. Com ela, um valor incompleto é formatado até onde der e
  o número não é validado.
- obfuscate (bool, opcional): Se deve esconder dígitos com "*". O padrão é False.
  A máscara é "sn" se nenhuma for informada.

Retorna:

- str: O número de telefone formatado para exibição ou None se não for válido e nem mask nem obfuscate forem informados.

Exemplo:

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

Remove símbolos do número de telefone. Esta função recebe um número de telefone como entrada e remove todos os símbolos, como parênteses '()', traços '-' e espaços ' '.

Argumentos:

- phone (str): O número de telefone de entrada que contém os símbolos a serem removidos.

Retorna:

- str: Uma nova string com os símbolos especificados removidos.

Exemplo:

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

Remove o código internacional (+55) de uma string que contém um número de telefone brasileiro, mantendo outros caracteres especiais.

Argumentos:

- phone (str): O número de telefone de entrada que pode conter o código internacional.

Retorna:

- str: Uma nova string sem o código internacional, preservando outros caracteres especiais.

Exemplo:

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

Gera um número de telefone aleatório válido.

Argumentos:

- type (str): Pode ser "landline", "mobile" ou "service".
                Se não for especificado, a função gera um número
                aleatório fixo ou de celular.

Retorna:

- str: Um número de telefone válido gerado aleatoriamente.

Exemplo:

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

Remove os caracteres de formatação de um telefone e retorna só os dígitos, até
11.

O código do país também é removido.

Argumentos:

- phone (str ou int): O número de telefone.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_phone
>>> parse_phone("+55 (11) 98888-7777")
'11988887777'
```

### is_valid_landline_phone

Verifica se um número de telefone é um fixo brasileiro válido.

Diferente de is_valid_phone, aceita números formatados e com o código do país,
e confere se o DDD existe.

Argumentos:

- phone (str): O número de telefone.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_landline_phone
>>> is_valid_landline_phone("(11) 3000-0000")
True
>>> is_valid_landline_phone("(20) 3000-0000")
False
```

### is_valid_mobile_phone

Verifica se um número de telefone é um celular brasileiro válido.

Diferente de is_valid_phone, aceita números formatados e com o código do país,
e confere se o DDD existe.

Argumentos:

- phone (str): O número de telefone.
- version (int, opcional): 1 (padrão), ou 2 para recusar os números de
  satélite, que começam com 700.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_mobile_phone
>>> is_valid_mobile_phone("+55 11 98765-4321")
True
>>> is_valid_mobile_phone("(11) 3000-0000")
False
```

### is_valid_service_phone

Verifica se um número de telefone é um número de serviço brasileiro válido.

Números de serviço são 0800 e similares, 4004 e 3003, e códigos de utilidade
pública, como 190.

Argumentos:

- phone (str): O número de telefone.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_service_phone
>>> is_valid_service_phone("0800 123 4567")
True
>>> is_valid_service_phone("190")
True
>>> is_valid_service_phone("(11) 3000-0000")
False
```

## Chave Pix

### is_valid_pix_key

Valida uma chave Pix de acordo com os formatos de chave do DICT.

Argumentos:

- pix_key (str): A chave Pix.
- accept (list[str], opcional): Os tipos de chave aceitos: "cpf", "cnpj",
  "email", "phone" e "evp" (chave aleatória). Aceita todos por padrão.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_pix_key
>>> is_valid_pix_key("123.456.789-09")
True
>>> is_valid_pix_key("123.456.789-09", accept=["email"])
False
```

### get_pix_key_info

Identifica o tipo de uma chave Pix e retorna a chave na forma canônica.

Argumentos:

- pix_key (str): A chave Pix.

Retorna:

- PixKeyInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

```python
>>> from brutils import get_pix_key_info
>>> get_pix_key_info("(11) 98765-4321")
{'type': 'phone', 'value': '+5511987654321'}
```

## Pix Copia e Cola

### generate_pix_payload

Gera o payload de um BR Code Pix, a string por trás de um QR Code Pix e do Pix
copia e cola.

Argumentos:

- merchant_name (str, opcional): O nome de quem recebe, cortado em 25
  caracteres.
- merchant_city (str, opcional): A cidade de quem recebe, cortada em 15
  caracteres.
- key (str, opcional): A chave Pix, para um payload estático.
- url (str, opcional): A URL da cobrança, sem "https://", para um payload
  dinâmico. Informe esta ou a chave.
- amount (float ou Decimal, opcional): O valor em reais. Se ausente, quem paga
  escolhe. Só com chave.
- txid (str, opcional): O identificador da cobrança, com até 25 letras e
  dígitos. Só com chave.
- description (str, opcional): Uma mensagem para quem paga.

Retorna:

- str ou None: O payload ("copia e cola"), ou None se algum parâmetro for
  inválido.

Exemplo:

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

Valida o payload de um BR Code Pix, a string por trás de um QR Code Pix e do
Pix copia e cola.

Argumentos:

- pix_payload (str): O payload.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_pix_payload
>>> is_valid_pix_payload(
...     "00020126580014br.gov.bcb.pix0136123e4567-e12b-12d1-a456-4266554400005204000053039865802BR5913Fulano de Tal6008BRASILIA62070503***63041D3D",
... )
True
```

### get_pix_payload_info

Decompõe o payload de um BR Code Pix, a string por trás de um QR Code Pix e do
Pix copia e cola, em seus campos.

Argumentos:

- pix_payload (str): O payload.

Retorna:

- PixPayloadInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Verificar se uma string corresponde a um endereço de e-mail válido.

Argumentos:

- email (str): A string de entrada a ser verificada.

Retorna:

- bool: Verdadeiro se o email for um endereço de e-mail válido, Falso
          caso contrário.

Exemplo:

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

## Número

### convert_number_to_words

Formata um inteiro como número cardinal por extenso em português.

Argumentos:

- number (int ou float ou Decimal): O número. As casas decimais são ignoradas.
- gender (str, opcional): "masculine" (padrão) ou "feminine".

Retorna:

- str: O número por extenso, "" se for inválido ou maior que 999 trilhões.

Exemplo:

```python
>>> from brutils import convert_number_to_words
>>> convert_number_to_words(1234)
'mil duzentos e trinta e quatro'
>>> convert_number_to_words(2, gender="feminine")
'duas'
```

## Texto

### capitalize

Coloca em maiúsculas as iniciais de um texto do jeito que se escreve um nome de
pessoa, de empresa ou um endereço no Brasil.

Argumentos:

- text (str): O texto.
- lower_case_words (list[str], opcional): As palavras mantidas em minúsculas,
  no lugar das preposições padrão.
- upper_case_words (list[str], opcional): As palavras mantidas em maiúsculas,
  no lugar das siglas padrão.

Retorna:

- str: O texto com as iniciais maiúsculas, "" se o valor não for uma string.

Exemplo:

```python
>>> from brutils import capitalize
>>> capitalize("MARIA DA SILVA E SOUZA LTDA")
'Maria da Silva e Souza LTDA'
>>> capitalize("santa bárbara d'oeste/sp")
"Santa Bárbara d'Oeste/SP"
```

### remove_accents

Remove os sinais diacríticos (acentos, tis, cedilhas) de um texto.

Argumentos:

- text (str): O texto.

Retorna:

- str: O texto sem acentos, "" se o valor não for uma string.

Exemplo:

```python
>>> from brutils import remove_accents
>>> remove_accents("São João del-Rei")
'Sao Joao del-Rei'
```

## Data

## convert_date_to_text

> **Obsoleta**: continua funcionando, mas em código novo use
> [convert_date_to_words](#convert_date_to_words).

Converte uma data em sua representação textual.

Argumentos:
 - date (str): Uma string no formato dd/mm/aaaa

Retorna:
 - A represetação textual da data ou None caso a data esteja mal formatada ou a data seja inválida.

Exemplo:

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

Escreve uma data por extenso.

Argumentos:

- date (date ou str): A data. Uma string tem o formato "dd/mm/aaaa" ou
  "aaaa-mm-dd".
- style (str, opcional): "full" (padrão) escreve tudo por extenso, "month" só o
  mês.
- weekday (bool, opcional): Se começa com o dia da semana. O padrão é False.

Retorna:

- str: A data por extenso, em minúsculas, "" se for inválida.

Exemplo:

```python
>>> from brutils import convert_date_to_words
>>> convert_date_to_words("01/03/2024")
'primeiro de março de dois mil e vinte e quatro'
>>> convert_date_to_words("2024-03-01", style="month")
'1º de março de 2024'
>>> convert_date_to_words("01/03/2024", style="month", weekday=True)
'sexta-feira, 1º de março de 2024'
```

## CNH

### is_valid_cnh

Verifica se o número de registro de CNH (Carteira de Habilitação Nacional) brasileiro é válido.
Para que um número de CNH seja considerado válido, a entrada deve ser uma string contendo
exatamente 11 dígitos numéricos. Esta função não verifica se o número da CNH é real, apenas
valida os dígitos verificadores.

Argumentos:

- cnh (str): A string contendo o número de registro de CNH a ser verificado.

Retorno:

- bool: True se o número de registro da CNHN for válido (11 dígitos), False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cnh
>>> is_valid_cnh("12345678901")
False
>>> is_valid_cnh("A2C45678901")
False
>>> is_valid_cnh("09770304734")
True
>>> is_valid_cnh("097703047-34")
True
```

### format_cnh

Formata um número de CNH.

Argumentos:

- cnh (str ou int): A CNH.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.
- obfuscate (bool, opcional): Se deve esconder dígitos com "*". O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_cnh
>>> format_cnh("97625655678")
'976256556-78'
>>> format_cnh("97625655678", obfuscate=True)
'***256556-**'
```

### parse_cnh

Remove os caracteres de formatação de uma CNH e retorna só os dígitos.

Argumentos:

- cnh (str ou int): A CNH.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cnh
>>> parse_cnh("976256556-78")
'97625655678'
```

### generate_cnh

Gera um número de CNH aleatório e válido.

Retorna:

- str: Um valor aleatório e válido.

Exemplo:

```python
>>> from brutils import generate_cnh
>>> generate_cnh()
"97625655678"
```

## CAEPF

### format_caepf

Formata um número CAEPF com a máscara oficial.

Argumentos:

- caepf (str ou int): O CAEPF.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_caepf
>>> format_caepf("29311861000184")
'293.118.610/001-84'
```

### parse_caepf

Remove os caracteres de formatação de um CAEPF e retorna só os dígitos.

Argumentos:

- caepf (str ou int): O CAEPF.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_caepf
>>> parse_caepf("293.118.610/001-84")
'29311861000184'
```

### is_valid_caepf

Verifica se um número CAEPF é válido.

Argumentos:

- caepf (str ou int): O CAEPF.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_caepf
>>> is_valid_caepf("293.118.610/001-84")
True
>>> is_valid_caepf("293.118.610/001-85")
False
```

## CEI

### format_cei

Formata um número CEI com a máscara usual "00.000.00000/00".

Argumentos:

- cei (str ou int): O CEI.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_cei
>>> format_cei("115830024985")
'11.583.00249/85'
```

### parse_cei

Remove os caracteres de formatação de um CEI e retorna só os dígitos.

Argumentos:

- cei (str ou int): O CEI.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cei
>>> parse_cei("11.583.00249/85")
'115830024985'
```

### is_valid_cei

Verifica se um número CEI é válido.

Argumentos:

- cei (str ou int): O CEI.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cei
>>> is_valid_cei("11.583.00249/85")
True
>>> is_valid_cei("11.583.00249/86")
False
```

## Certidão de Registro Civil

### format_certidao

Formata a matrícula de uma certidão de registro civil na máscara impressa da
norma.

Argumentos:

- certidao (str ou int): A matrícula da certidão.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_certidao
>>> format_certidao("10453901552013100012021000012321")
'104539 01 55 2013 1 00012 021 0000123 21'
```

### parse_certidao

Remove os caracteres de formatação da matrícula de uma certidão de registro
civil e retorna só os dígitos.

Argumentos:

- certidao (str ou int): A matrícula da certidão.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_certidao
>>> parse_certidao("104539 01 55 2013 1 00012 021 0000123 21")
'10453901552013100012021000012321'
```

### is_valid_certidao

Valida a matrícula de uma certidão de registro civil (nascimento, casamento,
óbito e os demais atos mantidos por uma serventia de registro civil das pessoas
naturais).

Argumentos:

- certidao (str): A matrícula da certidão.
- accept (list[str], opcional): Os tipos de certidão aceitos: "birth",
  "marriage", "religious-marriage", "death", "stillbirth", "banns", "other",
  "emancipation" e "interdiction". Aceita todos por padrão.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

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

Decompõe a matrícula de uma certidão de registro civil em seus campos.

Argumentos:

- certidao (str): A matrícula da certidão.

Retorna:

- CertidaoInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Formata um número CNO com a máscara oficial.

Argumentos:

- cno (str ou int): O CNO.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_cno
>>> format_cno("110840168062")
'11.084.01680/62'
```

### parse_cno

Remove os caracteres de formatação de um CNO e retorna só os dígitos.

Argumentos:

- cno (str ou int): O CNO.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cno
>>> parse_cno("11.084.01680/62")
'110840168062'
```

### is_valid_cno

Valida um número CNO, o registro de uma obra de construção civil na Receita
Federal.

Argumentos:

- cno (str ou int): O CNO.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cno
>>> is_valid_cno("11.084.01680/62")
True
>>> is_valid_cno("11.084.01680/63")
False
```

## CNS

### is_valid_cns

Verifica se um número do CNS (Cartão Nacional de Saúde) é válido. Não verifica
se o CNS realmente existe. O definitivo começa com 1 ou 2, e o provisório com 7,
8 ou 9.

Argumentos:

- cns (str ou int): O CNS.

Retorna:

- bool: True se o CNS for válido, False caso contrário.

Exemplo:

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

Formata um número do CNS em grupos de 3, 4, 4 e 4 dígitos.

Argumentos:

- cns (str ou int): O CNS.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_cns
>>> format_cns("161243374450004")
'161 2433 7445 0004'
>>> format_cns("1612")
'161 2'
```

### parse_cns

Remove os caracteres de formatação de um número do CNS e retorna só os dígitos.

Argumentos:

- cns (str ou int): O CNS.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cns
>>> parse_cns("161 2433 7445 0004")
'161243374450004'
```

### remove_symbols_cns

Remove só os símbolos "-", "." e " " de um CNS e mantém os demais.

Argumentos:

- cns (str): O CNS.

Retorna:

- str: O CNS sem esses símbolos.

Exemplo:

```python
>>> from brutils import remove_symbols_cns
>>> remove_symbols_cns("161 2433 7445 0004")
'161243374450004'
```

### generate_cns

Gera um número do CNS aleatório e válido.

Argumentos:

- is_final (bool, opcional): True (padrão) para um CNS definitivo, False para
  um provisório.

Retorna:

- str: Um valor aleatório e válido.

Exemplo:

```python
>>> from brutils import generate_cns
>>> generate_cns()
"161243374450004"
>>> generate_cns(is_final=False)
"905885616557480"
```

## Inscrição Estadual

### is_valid_ie

Verifica se uma inscrição estadual (IE) é válida.

Argumentos:

- ie (str, opcional): A inscrição estadual.
- uf (str, opcional): A sigla do estado.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_ie
>>> is_valid_ie("01.349.541/474-57", "AC")
True
>>> is_valid_ie("01.349.541/474-57", "SP")
False
```

## Registro Profissional

### is_valid_registro_profissional

Verifica a estrutura de um número de registro em conselho profissional
(registro/inscrição profissional).

Só o formato é conferido: esses conselhos não publicam um dígito verificador.

Argumentos:

- registration (str, opcional): O número do registro.
- council (str, opcional): O conselho: "OAB", "CRM", "CRO", "CRP" ou "CRC".
- uf (str, opcional): O estado de que o registro deve ser. Qualquer um por
  padrão.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_registro_profissional
>>> is_valid_registro_profissional("123456/SP", "OAB")
True
>>> is_valid_registro_profissional("123456/SP", "OAB", uf="RJ")
False
```

## SUFRAMA

### format_suframa

Formata uma Inscrição SUFRAMA como `SS.NNNN.LLD`.

Argumentos:

- suframa (str ou int): A Inscrição SUFRAMA.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_suframa
>>> format_suframa("123456789")
'12.3456.789'
```

### parse_suframa

Remove os caracteres de formatação de uma Inscrição SUFRAMA e retorna só os
dígitos.

Argumentos:

- suframa (str ou int): A Inscrição SUFRAMA.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_suframa
>>> parse_suframa("12.3456.789")
'123456789'
```

### is_valid_suframa

Verifica se uma Inscrição SUFRAMA é válida.

Argumentos:

- suframa (str): A Inscrição SUFRAMA.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_suframa
>>> is_valid_suframa("12.3456.789")
True
>>> is_valid_suframa("12.3456.780")
False
```

### generate_suframa

Gera uma Inscrição SUFRAMA aleatória com dígito verificador válido.

Retorna:

- str: Um valor aleatório e válido.

Exemplo:

```python
>>> from brutils import generate_suframa
>>> generate_suframa()
"123456789"
```

## Placa de Carro

### is_valid_license_plate

Verifica se uma placa de carro é válida.
Esta função não verifica se a placa de carro é uma placa de carro real,
apenas valida o formato da string.

Argumentos:

- license_plate (str): Uma string representando uma placa de carro.
- type (str): "old_format" (ou "LLLNNNN") ou "mercosul" (ou "LLLNLNN").
                Se não especificado, verifica um ou outro.

Retorna:

- bool: True se a placa de carro for válida, False caso contrário.

Exemplo:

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

Formata uma placa de carro no padrão correto.
Esta função recebe uma placa de carro em qualquer formato (LLLNNNN ou LLLNLNN) e retorna uma versão formatada.

Argumentos:

- license_plate (str): Uma string representando uma placa de carro.

Retorna:

- str: A string da placa de carro formatada ou
         'None' se a entrada for inválida.

Exemplo:

```python
>>> from brutils import format_license_plate
>>> format_license_plate("ABC1234")
"ABC-1234"
# formato antigo (contém traço)
>>> format_license_plate("abc1234")
"ABC-1234"
# formato antigo (contém traço)
>>> format_license_plate("ABC1D23")
"ABC1D23"
# formato mercosul
>>> format_license_plate("abc1d23")
"ABC1D23"
# formato mercosul
>>> format_license_plate("ABCD123")
None
```

### remove_symbols_license_plate

Remove o símbolo de hífen (-) de uma string de placa de carro.

Argumentos:

- license_plate_number (str): Uma string de placa de carro contendo símbolos a serem removidos.

Retorna:

- str: A string da placa de carro com os símbolos especificados removidos.

Exemplo:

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

Gera uma placa de carro válida no formato especificado. Caso nenhum formato seja fornecido, ele retornará uma placa de carro no formato Mercosul.

Argumentos:

- format (str): O formato desejado para a placa de carro. 'LLLNNNN' para o formato antigo ou 'LLLNLNN' para o formato Mercosul. O padrão é 'LLLNLNN'.

Retorna:

- str: Um número de placa de carro gerado aleatoriamente ou
   None se o formato for inválido.

Exemplo:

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

Converte uma placa de carro no formato antigo (LLLNNNN) para o formato Mercosul (LLLNLNN).

Argumentos:

- license_plate(str): Uma string com o tamanho adequado que representa a placa no formato antigo.

Retorna:

- str: A placa Mercosul convertida (LLLNLNN) ou None se a entrada for inválida.

Exemplo:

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

Retorna o formato de uma placa de carro. 'LLLNNNN' para o formato antigo e
'LLLNLNN' para o formato Mercosul.

Argumentos:

- license_plate (str): Uma string de placa de carro sem símbolos.

Retorna:

- str: O formato da placa de carro (LLLNNNN, LLLNLNN) ou
         'None' se o formato for inválido.

Exemplo:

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

Remove os caracteres de formatação de uma placa e retorna só as letras e os
dígitos, em maiúsculas.

Argumentos:

- license_plate (str): A placa.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_license_plate
>>> parse_license_plate("abc-1234")
'ABC1234'
```

## GTIN

### is_valid_gtin

Verifica se um GTIN é válido.

Argumentos:

- gtin (str): O GTIN (número do código de barras).
- lengths (list[int], opcional): Os tamanhos aceitos: 8, 12, 13 e 14. Aceita
  todos por padrão.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_gtin
>>> is_valid_gtin("7890000000017")
True
>>> is_valid_gtin("7890000000017", lengths=[8])
False
```

### get_gtin_info

Lê os campos de um GTIN.

Argumentos:

- gtin (str): O GTIN (número do código de barras).

Retorna:

- GtinInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Formata um ISBN-13 com hifens entre os seus elementos.

Argumentos:

- isbn (str): O ISBN-13.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_isbn
>>> format_isbn("9788533302273")
'978-85-333-0227-3'
```

### parse_isbn

Remove o rótulo e os caracteres de formatação de um ISBN e retorna só os
dígitos.

Argumentos:

- isbn (str): O ISBN-13.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_isbn
>>> parse_isbn("ISBN 978-85-333-0227-3")
'9788533302273'
```

### is_valid_isbn

Verifica se um ISBN-13 é válido.

Argumentos:

- isbn (str): O ISBN-13.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_isbn
>>> is_valid_isbn("978-85-333-0227-3")
True
>>> is_valid_isbn("978-85-333-0227-4")
False
```

### get_isbn_info

Decompõe um ISBN-13 em seus elementos.

Argumentos:

- isbn (str): O ISBN-13.

Retorna:

- IsbnInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

## Chassi

### is_valid_vin

Verifica se um chassi (VIN, Vehicle Identification Number) é válido.

Argumentos:

- vin (str): O número do chassi (VIN).
- check_digit (bool, opcional): Se deve conferir o nono caractere. Nem todo
  mercado o usa, e o Brasil não o exige. O padrão é False.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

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

Verifica se o número PIS/PASEP é valido. Apenas números, formatados como string. Não verifica se o PIS/PASEP realmente existe.

Referências:

- <https://www.macoratti.net/alg_pis.htm>.

Argumentos:

- pis (str): Número PIS como uma string com o comprimento apropriado.

Retorna:

- bool: True se o PIS for válido, False caso contrário.

Exemplo:

```python
from brutils import is_valid_pis
>>> is_valid_pis("82178537464")
False
>>> is_valid_pis("12082043519")
True
```

### format_pis

Formata uma string de PIS (Programa de Integração Social) válida com símbolos e adiciona símbolos de formatação padrão para exibição.

Argumentos:

- pis (str): Uma string válida de PIS contendo apenas números.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.
- obfuscate (bool, opcional): Se deve esconder dígitos com "*". O padrão é
  False.

Retorna:

- str: Uma string de PIS formatada com símbolos visuais padrão ou None se a entrada for inválida.

Exemplo:

```python
from brutils import format_pis
>>> format_pis("17033259504")
'170.33259.50-4'
>>> format_pis("12013128292")
'120.13128.29-2'
```

### remove_symbols_pis

Esta função recebe uma string de PIS (Programa de Integração Social) com símbolos de formatação e retorna uma versão limpa sem símbolos. Remove apenas os símbolos "-" e "." , propositalmente não remove outros símbolos.

Argumentos:

- pis (str): Uma string de PIS que pode conter símbolos de formatação.

Retorna:

- str: Uma string de PIS limpa, sem símbolos de formatação.

Exemplo:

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

Gera uma string de dígitos contendo um número de um PIS brasileiro válido aleatório.

Retorna:

- str: Um número PIS válido gerado aleatoriamente como string.

Exemplo:

```python
from brutils import generate_pis
>>> generate_pis()
'61352489741'
>>> generate_pis()
'73453349671'
```

### parse_pis

Remove os caracteres de formatação de um número de PIS e retorna só os dígitos.

Argumentos:

- pis (str ou int): O PIS.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_pis
>>> parse_pis("123.45678.90-9")
'12345678909'
```

## Processo Jurídico

## is_valid_legal_process

Verifica se um ID de processo jurídico é válido, não verifica se o ID de processo jurídico é um ID de processo
jurídico real; ela apenas valida o formato da string.

Argumentos:

- legal_process_id (str): Uma string contendo apenas dígitos que representa
                            o ID do processo jurídico.

Retorna:

- bool: True se o ID do processo jurídico for válido, False caso
          contrário.

Examplo:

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

Formata um ID de processo jurídico em um formato padrão.

Argumentos:

- legal_process_id (str): Uma string de 20 dígitos que representa o ID do
                            processo jurídico.
- pad (bool, opcional): Se deve completar com zeros à esquerda. Nesse caso são
  aceitos símbolos e números inteiros. O padrão é False.

Retorna:

- str: O ID do processo jurídico formatado ou None se a entrada for inválida.

Exemplo:

```python
>>> from brutils import format_legal_process
>>> format_legal_process('23141945820055070079')
'2314194-58.2005.5.07.0079'
>>> format_legal_process('00000000000000000000')
'0000000-00.0000.0.00.0000'
>>> format_legal_process('2080-25.2012.5.15.0049', pad=True)
'0002080-25.2012.5.15.0049'
```

### remove_symbols_legal_process

Remove símbolos específicos de um processo jurídico fornecido.

Esta função recebe um processo jurídico como entrada e remove todas as
ocorrências dos caracteres '.' e '-' dele.

Argumentos:

- legal_process (str): Um processo jurídico contendo símbolos a serem
                         removidos.

Retorna:

- str: A string do processo jurídico com os símbolos especificados removidos.

Exemplo:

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

Gera um número válido aleatório de ID de processo jurídico.

Argumentos:

- year (int): O ano para o ID do processo jurídico (o padrão é o ano atual).
                Não pode ser um ano do passado.
- orgao (int): O órgão (1-9) para o ID do processo jurídico
                 (o padrão é aleatório).

Retorna:

- str: Um ID de processo jurídico gerado aleatoriamente.
         None caso algum dos argumento seja inválido.

Exemplo:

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

Remove os caracteres de formatação de um número de processo judicial e retorna
só os dígitos.

Argumentos:

- legal_process_id (str ou int): O número do processo jurídico.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_legal_process
>>> parse_legal_process("0002080-25.2012.5.15.0049")
'00020802520125150049'
```

### get_legal_process_info

Lê os campos de um número de processo jurídico (NNNNNNN-DD.AAAA.J.TR.OOOO).

Argumentos:

- legal_process_id (str): O número do processo jurídico.

Retorna:

- LegalProcessInfo ou None: Os dados, ou None se o valor for inválido ou não
  for encontrado.

Exemplo:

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

## Titulo Eleitoral

### is_valid_voter_id

Verifica se um número de Título de Eleitor brasileiro é válido. Não verifica se realmente existe.

Referências:

- <https://pt.wikipedia.org/wiki/T%C3%ADtulo_de_eleitor>
- <http://clubes.obmep.org.br/blog/a-matematica-nos-documentos-titulo-de-eleitor/>

Argumentos:

- voter_id (str): string representando o número do título de eleitor a ser verificado.

Retorna:

- bool: True se o número do título de eleitor for válido. False, caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_voter_id
>>> is_valid_voter_id('123456789011')
False
>>> is_valid_voter_id('427503840213')
True
```

### format_voter_id

Formata um número de Título de Eleitor para exibição visual.

Esta função recebe uma string de Título de Eleitor contendo
apenas números como entrada e adiciona os espaços de formatação
padrão para exibição.

Argumentos:
  * voter_id (str): Uma string de Título de Eleitor contendo apenas números.
  * pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
    False.
  * obfuscate (bool, opcional): Se deve esconder dígitos com "*". O padrão é
    False.

Retorna:
  * str: O Título de Eleitor formatado com os espaços, se for válido.
         Retorna None se não for válido.

Exemplo:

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

Gera uma string de dígitos de Título de Eleitor válida aleatória a partir de um estado brasileiro informado.

Args:
  * federative_union (str): Unidade Federativa para o título de eleitor que será gerado. O valor padrão "ZZ" é usado para Títulos de Eleitor emitidos para estrangeiros.

Retorna:
  * str: Um Título de Eleitor válido gerado aleatoriamente.

Exemplo:

```python
>>> from brutils import generate_voter_id
>>> generate_voter_id()
'183475722801'
>>> generate_voter_id(federative_union ="MG")
'950125640248'
```

### parse_voter_id

Remove os caracteres de formatação de um título de eleitor e retorna só os
dígitos.

Argumentos:

- voter_id (str ou int): O título de eleitor.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_voter_id
>>> parse_voter_id("6908 4709 28 28")
'690847092828'
```

### get_voter_id_info

Lê os campos de um título de eleitor.

Argumentos:

- voter_id (str): O título de eleitor.

Retorna:

- VoterIdInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

> **Obsoleta**: continua funcionando, mas em código novo use
> [get_state_by_ibge_code](#get_state_by_ibge_code).

Converte um determinado código do IBGE (string de 2 dígitos) para sua UF (abreviatura estadual) correspondente.

Args:
  * code (str): O código IBGE de 2 dígitos a ser convertido.

Retorna:
  * str or None: O código UF correspondente ao código IBGE, ou None se o
                 código IBGE for inválido.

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

Retorna o código IBGE para um dado nome de município e código de UF.

Essa função recebe uma string representando o nome de um município e o código da UF, e retorna o código IBGE correspondente (string). A função lida com os nomes ignorando diferenças de maiúsculas, acentos, tratando o caractere "ç" como "c", e ignorando diferenças de maiúsculas para o código da UF.

Argumentos:
  * municipality_name (str): O nome do município.
  * uf (str): O código UF do estado.

Retorna:
  * str: O código IBGE do município. Retorna None se o nome não for válido ou não existir.

Exemplo:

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

Retorna o nome do município e a UF para um código do IBGE.

Args:
  * code (str): O código do IBGE para o município.

Returns:
  * tuple: Retorna uma Tupla formatado como ("Município", "UF").
  * None: Retorna None se o código for inválido.

Example:

```python
>>> from brutils import get_municipality_by_code
>>> get_municipality_by_code(3550308)
("São Paulo", "SP")
```

### convert_uf_to_name

> **Obsoleta**: continua funcionando, mas em código novo use
> [get_state_name_by_code](#get_state_name_by_code).

Converte um código de UF brasileiro (por exemplo, 'SP') no nome completo do estado ('São Paulo').

A busca é case-insensitive (não diferencia maiúsculas de minúsculas) e ignora espaços em branco ao redor.

Argumentos:
  * uf (str): Código de UF com duas letras.

Retorna:
  * str | None: O nome completo do estado, ou ``None`` se o código for inválido.

Exemplo:

```python
>>> from brutils.ibge.uf import convert_uf_to_name
>>> convert_uf_to_name('SP')
'São Paulo'
>>> convert_uf_to_name('rj')
'Rio de Janeiro'
```

### convert_name_to_uf

> **Obsoleta**: continua funcionando, mas em código novo use
> [get_state_code_by_name](#get_state_code_by_name).

Converte o nome completo de um estado brasileiro para seu código UF.

Esta função recebe o nome completo de um estado brasileiro e retorna o código UF de duas letras correspondente. A comparação ignora maiúsculas/minúsculas e acentos.

Argumentos:
  * state_name (str): O nome completo do estado (por exemplo, 'São Paulo', 'sao paulo').

Retorna:
  * str | None: O código UF se encontrado, ou None se o nome do estado for inválido.

Exemplo:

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
>>> convert_name_to_uf('Estado Inválido')
>>>
```

### get_municipalities

Retorna os municípios publicados pelo IBGE, com filtro opcional por estado.

A lista é uma cópia dentro do pacote: não há acesso à rede.

Argumentos:

- uf (str, opcional): A sigla do estado. Sem ela são retornados os municípios
  de todos os estados, e None é inválido.

Retorna:

- list[Municipality]: A lista, vazia se nada for encontrado.

Exemplo:

```python
>>> from brutils import get_municipalities
>>> get_municipalities("DF")
[{'code': '5300108', 'name': 'Brasília', 'state_code': 'DF'}]
```

### get_municipalities_by_area_code

Obtém os municípios que discam um DDD.

Argumentos:

- area_code (str ou int): O DDD.

Retorna:

- list[Municipality]: A lista, vazia se nada for encontrado.

Exemplo:

```python
>>> from brutils import get_municipalities_by_area_code
>>> get_municipalities_by_area_code("68")[0]
{'code': '1200013', 'name': 'Acrelândia', 'state_code': 'AC'}
```

### get_states

Obtém a lista de todos os estados com siglas e nomes.

Retorna:

- list[State]: A lista, vazia se nada for encontrado.

Exemplo:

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

Obtém os estados de uma Grande Região.

Argumentos:

- region_code (str): A região: "N", "NE", "SE", "S" ou "CO".

Retorna:

- list[State]: A lista, vazia se nada for encontrado.

Exemplo:

```python
>>> from brutils import get_states_by_region
>>> [state["code"] for state in get_states_by_region("S")]
['PR', 'RS', 'SC']
```

### get_state_by_ibge_code

Obtém o estado cujo código IBGE de 2 dígitos ("cUF", o Código da Unidade da
Federação) corresponde ao valor informado.

Argumentos:

- code (str ou int): O código IBGE do estado, com 2 dígitos.

Retorna:

- State ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Obtém o estado a que pertence um CEP, pelas faixas de CEP de cada estado.

Argumentos:

- cep (str ou int): O CEP.

Retorna:

- State ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Obtém a capital de um estado como município.

Argumentos:

- uf (str): A sigla do estado.

Retorna:

- Municipality ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

```python
>>> from brutils import get_state_capital
>>> get_state_capital("SP")
{'code': '3550308', 'name': 'São Paulo', 'state_code': 'SP'}
```

### get_timezone_by_state

Obtém o nome do fuso horário na base IANA (zona tzdata) de um estado.

Argumentos:

- uf (str): A sigla do estado.

Retorna:

- str ou None: O fuso horário da capital, ou None se o estado não existir.

Exemplo:

```python
>>> from brutils import get_timezone_by_state
>>> get_timezone_by_state("AM")
'America/Manaus'
```

### get_regions

Obtém as cinco Grandes Regiões do Brasil, com códigos e identificadores do
IBGE.

Retorna:

- list[Region]: A lista, vazia se nada for encontrado.

Exemplo:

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

Obtém a sigla de um estado a partir do nome. Acentos, maiúsculas e espaços a
mais são ignorados.

Argumentos:

- name (str): O nome do estado.

Retorna:

- str ou None: A sigla, None se o nome não for encontrado.

Exemplo:

```python
>>> from brutils import get_state_code_by_name
>>> get_state_code_by_name("São Paulo")
'SP'
>>> get_state_code_by_name("rio  grande do sul")
'RS'
```

### get_state_name_by_code

Obtém o nome de um estado a partir da sigla. Maiúsculas e espaços nas pontas
são ignorados.

Argumentos:

- code (str): A sigla do estado.

Retorna:

- str ou None: O nome, None se a sigla não for encontrada.

Exemplo:

```python
>>> from brutils import get_state_name_by_code
>>> get_state_name_by_code("SP")
'São Paulo'
>>> get_state_name_by_code("rj")
'Rio de Janeiro'
```

## DDD

### get_area_code_info

Obtém o estado (e a região) a que pertence um DDD.

Argumentos:

- area_code (str ou int): O DDD.

Retorna:

- AreaCodeInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Obtém todos os DDDs que atendem um estado, segundo o Plano Geral de Numeração.

Argumentos:

- uf (str): A sigla do estado.

Retorna:

- list[int]: A lista, vazia se nada for encontrado.

Exemplo:

```python
>>> from brutils import get_area_codes_by_state
>>> get_area_codes_by_state("SC")
[42, 47, 48, 49]
```

### get_area_code_by_municipality_code

Obtém o DDD em vigor de um município a partir do código IBGE de 7 dígitos.

Argumentos:

- code (str ou int): O código IBGE do município, com 7 dígitos.

Retorna:

- int ou None: O DDD, ou None se o município não existir.

Exemplo:

```python
>>> from brutils import get_area_code_by_municipality_code
>>> get_area_code_by_municipality_code("3550308")
11
```

## Feriados

### is_holiday

Verifica se uma determinada data é um feriado nacional ou estadual no Brasil.

Esta função recebe um objeto `datetime` como a data e uma UF opcional (Unidade Federativa) para especificar feriados estaduais. Retorna `True` se a data for um feriado, `False` se não for, ou `None` se a data ou UF forem inválidas. Nota: a função não abrange feriados municipais.

Argumentos:

- `date (datetime)`: A data a ser verificada.
- `uf (str, opcional)`: A abreviação do estado (UF) para verificar feriados estaduais. Se não fornecido, apenas feriados nacionais são considerados.

Retorna:

- `bool | None`: `True` se a data for um feriado, `False` se não for, ou `None` se a data ou UF forem inválidas.

Exemplo:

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

Obtém todos os feriados brasileiros de um ano.

Cada feriado aparece só nos anos em que a lei esteve em vigor. Feriados
municipais não são incluídos.

Argumentos:

- year (int, opcional): O ano, de 1900 a 2099.
- uf (str, opcional): A sigla do estado cujos feriados são incluídos. Sem ela
  só contam os nacionais, e None é inválido.

Retorna:

- list[Holiday]: O nome, a data e o tipo ("national", "state", "optional" ou
  "religious") de cada feriado, em ordem.

Exemplo:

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

Verifica se uma data é dia útil.

Argumentos:

- target_date (date): A data.
- uf (str, opcional): A sigla do estado cujos feriados são incluídos. Sem ela
  só contam os nacionais, e None é inválido.
- include_optional (bool, opcional): Se os pontos facultativos, como Carnaval e
  Corpus Christi, contam como folga. O padrão é True.
- include_saturday (bool, opcional): Se sábado conta como dia útil. O padrão é
  False.

Retorna:

- bool: True para um dia útil, False caso contrário ou se a data ou o estado
  for inválido.

Exemplo:

```python
>>> from datetime import date
>>> from brutils import is_business_day
>>> is_business_day(date(2024, 7, 8))
True
>>> is_business_day(date(2024, 7, 9), uf="SP")
False
```

### add_business_days

Soma um número de dias úteis a uma data.

Argumentos:

- target_date (date): A data.
- amount (int ou float): O número de dias úteis. Números negativos andam no
  outro sentido.
- uf (str, opcional): A sigla do estado cujos feriados são incluídos. Sem ela
  só contam os nacionais, e None é inválido.
- include_optional (bool, opcional): Se os pontos facultativos, como Carnaval e
  Corpus Christi, contam como folga. O padrão é True.
- include_saturday (bool, opcional): Se sábado conta como dia útil. O padrão é
  False.

Retorna:

- date ou None: A data encontrada, ou None se algum parâmetro for inválido.

Exemplo:

```python
>>> from datetime import date
>>> from brutils import add_business_days
>>> add_business_days(date(2024, 12, 24), 1)
datetime.date(2024, 12, 26)
```

### sub_business_days

Subtrai um número de dias úteis de uma data.

Argumentos:

- target_date (date): A data.
- amount (int ou float): O número de dias úteis. Números negativos andam no
  outro sentido.
- uf (str, opcional): A sigla do estado cujos feriados são incluídos. Sem ela
  só contam os nacionais, e None é inválido.
- include_optional (bool, opcional): Se os pontos facultativos, como Carnaval e
  Corpus Christi, contam como folga. O padrão é True.
- include_saturday (bool, opcional): Se sábado conta como dia útil. O padrão é
  False.

Retorna:

- date ou None: A data encontrada, ou None se algum parâmetro for inválido.

Exemplo:

```python
>>> from datetime import date
>>> from brutils import sub_business_days
>>> sub_business_days(date(2024, 12, 26), 1)
datetime.date(2024, 12, 24)
```

### difference_in_business_days

Conta o número de dias úteis entre duas datas.

Argumentos:

- later_date (date): A data final.
- earlier_date (date): A data inicial.
- uf (str, opcional): A sigla do estado cujos feriados são incluídos. Sem ela
  só contam os nacionais, e None é inválido.
- include_optional (bool, opcional): Se os pontos facultativos, como Carnaval e
  Corpus Christi, contam como folga. O padrão é True.
- include_saturday (bool, opcional): Se sábado conta como dia útil. O padrão é
  False.

Retorna:

- int ou None: O número de dias úteis, negativo se as datas estiverem trocadas,
  ou None se algum parâmetro for inválido. A data inicial conta, a final não.

Exemplo:

```python
>>> from datetime import date
>>> from brutils import difference_in_business_days
>>> difference_in_business_days(
...     date(2024, 12, 31),
...     date(2024, 12, 23),
... )
5
```

## Monetário

### format_currency

Formata um número seguindo o padrão monetário brasileiro. O número será formatado
adicionando o símbolo R$ como prefixo, vírgula como separador decimal, e ponto como
agrupador de milhar.

Argumentos:
  * value (float, int, str ou Decimal): Um número com ou sem casas decimais.
  * symbol (bool, opcional): Se adiciona o símbolo R$. O padrão é True.
  * precision (int, opcional): O número de casas decimais, de 0 a 20. O padrão é 2.

Retorna:
  * str ou None: O número formatado seguindo o padrão brasileiro.

Exemplo:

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

> **Obsoleta**: continua funcionando, mas em código novo use
> [convert_currency_to_words](#convert_currency_to_words).

Converte um valor monetário em reais para sua representação por extenso. Esta função recebe um número decimal representando um valor monetário em reais e o converte para uma string com o valor escrito por extenso em português do Brasil. Ela trata tanto a parte inteira (reais) quanto a parte fracionária (centavos), respeitando a gramática correta para os casos de singular e plural, bem como casos especiais como zero e valores negativos.

Argumentos:
- amount (decimal): O valor monetário a ser convertido por extenso.
  - A parte inteira representa os reais.
  - A parte decimal representa os centavos.
  - 2 casas decimais.

Retorna:
- str: Uma string com o valor monetário escrito por extenso em português do Brasil.
  - Retorna "Zero reais" para o valor 0,00.
  - Retorna None se o valor for inválido ou absolutamente maior que 1 quatrilhão.
  - Trata valores negativos, adicionando "Menos" no início da string.

Limitações:
  - Esta função pode perder precisão em ±1 centavo para casos em que o valor absoluto
    ultrapasse trilhões devido a erros de arredondamento de ponto flutuante.

Exemplo:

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

Converte uma string no formato monetário brasileiro em número.

Argumentos:

- value (str): O texto, como "R$ 1.234,56".
- precision (int ou float, opcional): O número de casas decimais de um texto
  sem separadores: "123456" é 1234.56. O padrão é 2.

Retorna:

- float: O número, 0.0 se o texto não tiver dígitos.

Exemplo:

```python
>>> from brutils import parse_currency
>>> parse_currency("R$ 1.234,56")
1234.56
>>> parse_currency("-10,5")
-10.5
```

### convert_currency_to_words

Escreve um valor em reais por extenso. Casas além dos centavos são descartadas.

Argumentos:

- amount (int ou float ou Decimal): O valor.

Retorna:

- str: O valor por extenso, em minúsculas, "" se for inválido.

Exemplo:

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

Formata um valor como boleto.

Argumentos:

- boleto (str ou int): O boleto, em linha digitável ou código de barras.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_boleto
>>> format_boleto("00190000090114971860168524522114675860000102656")
'00190.00009 01149.718601 68524.522114 6 75860000102656'
```

### parse_boleto

Remove os caracteres de formatação de um boleto e retorna só os dígitos.

Argumentos:

- boleto (str ou int): O boleto, em linha digitável ou código de barras.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_boleto
>>> parse_boleto(
...     "00190.00009 01149.718601 68524.522114 6 75860000102656",
... )
'00190000090114971860168524522114675860000102656'
```

### is_valid_boleto

Verifica se um número de boleto é válido.

Aceita boletos bancários e de arrecadação (tributos e contas de consumo), em
linha digitável ou código de barras.

Argumentos:

- boleto (str): O boleto, em linha digitável ou código de barras.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_boleto
>>> is_valid_boleto("00190000090114971860168524522114675860000102656")
True
>>> is_valid_boleto("00190000090114971860168524522114675860000102657")
False
```

### get_boleto_info

Extrai informações de um boleto.

"amount" está em centavos. Boletos de arrecadação também têm "type", "segment",
"value" (em reais) e "has_effective_value".

Argumentos:

- boleto (str): O boleto, em linha digitável ou código de barras.
- reference_date (date, opcional): A data usada para ler o fator de vencimento,
  que recomeça a cada 9000 dias. O padrão é hoje.

Retorna:

- BoletoInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Gera um número de boleto aleatório e válido.

Argumentos:

- type (str, opcional): "bancario" (padrão) ou "arrecadacao" (tributos e contas
  de consumo).

Retorna:

- str: Um valor aleatório e válido.

Exemplo:

```python
>>> from brutils import generate_boleto
>>> generate_boleto()
"00190000090114971860168524522114675860000102656"
```

## Banco

### get_banks

Retorna todos os bancos brasileiros com código de compensação (COMPE) da lista
de participantes do STR (Sistema de Transferência de Reservas) publicada pelo
Banco Central do Brasil.

A lista é uma cópia dentro do pacote: não há acesso à rede.

Retorna:

- list[Bank]: O código (COMPE), o ISPB e o nome de cada banco.

Exemplo:

```python
>>> from brutils import get_banks
>>> get_banks()[0]
{'code': '001', 'ispb': '00000000', 'name': 'Banco do Brasil S.A.'}
```

### get_bank_by_code

Consulta um banco brasileiro pelo código de compensação (COMPE).

Argumentos:

- code (str ou int): O código COMPE.

Retorna:

- Bank ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

```python
>>> from brutils import get_bank_by_code
>>> get_bank_by_code("001")
{'code': '001', 'ispb': '00000000', 'name': 'Banco do Brasil S.A.'}
```

### get_bank_by_ispb

Consulta um banco brasileiro pelo ISPB (Identificador do Sistema de Pagamentos
Brasileiro), que pode ser alfanumérico.

Argumentos:

- ispb (str ou int): O código ISPB, com 8 caracteres.

Retorna:

- Bank ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

```python
>>> from brutils import get_bank_by_ispb
>>> get_bank_by_ispb("60701190")
{'code': '341', 'ispb': '60701190', 'name': 'ITAÚ UNIBANCO S.A.'}
```

## Conta Bancária

### is_valid_bank_account

Valida uma conta bancária brasileira.

Banco do Brasil, Santander, Banrisul, Caixa, Bradesco, Nubank, Itaú, HSBC e
Citibank têm algoritmo próprio. Os bancos que não publicam o seu têm só o
formato conferido, e os demais usam os módulos 10 e 11 usuais.

Argumentos:

- bank_code (str, opcional): O código COMPE do banco, com 3 dígitos.
- agency (str, opcional): A agência, sem o dígito verificador.
- account (str, opcional): A conta, sem o dígito verificador.
- digit (str, opcional): O dígito verificador da conta.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_bank_account
>>> is_valid_bank_account("001", "1584", "00210169", "6")
True
>>> is_valid_bank_account("001", "1584", "00210169", "7")
False
```

## Cartão de Crédito

### is_valid_credit_card

Valida um número de cartão de pagamento (crédito ou débito) com o algoritmo de
Luhn.

Argumentos:

- credit_card (str ou int): O número do cartão.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_credit_card
>>> is_valid_credit_card("4111 1111 1111 1111")
True
>>> is_valid_credit_card("4111 1111 1111 1112")
False
```

## IBAN

### format_iban

Formata um IBAN no agrupamento de impressão da ISO 13616, em blocos de 4
caracteres.

Argumentos:

- iban (str): O IBAN.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_iban
>>> format_iban("BR1500000000000010932840814P2")
'BR15 0000 0000 0000 1093 2840 814P 2'
```

### parse_iban

Remove os caracteres de formatação de um IBAN, converte o resultado para
maiúsculas e retorna o IBAN compacto.

Argumentos:

- iban (str ou int): O IBAN.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_iban
>>> parse_iban("BR15 0000 0000 0000 1093 2840 814P 2")
'BR1500000000000010932840814P2'
```

### is_valid_iban

Verifica se um IBAN brasileiro é válido.

Argumentos:

- iban (str): O IBAN.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_iban
>>> is_valid_iban("BR1500000000000010932840814P2")
True
>>> is_valid_iban("BR1600000000000010932840814P2")
False
```

### get_iban_info

Decompõe um IBAN brasileiro em seus campos.

Argumentos:

- iban (str): O IBAN.

Retorna:

- IbanInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

## Natureza Jurídica

### is_valid_legal_nature

Valida se o código informado existe na tabela oficial. Aceita `NNNN` ou `NNN-N`.  
O valor é **normalizado** antes da checagem: remove espaços, mantém apenas dígitos e aceita hífen entre o 3º e 4º dígitos.

**Argumentos**
- `code (str)`: Código de 4 dígitos (ex.: `"2062"` ou `"206-2"`)

**Retorna**
- `bool`: `True` se existir na tabela, `False` caso contrário.

**Exemplo**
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

Retorna a **descrição oficial** do código de Natureza Jurídica. Aceita `NNNN` ou `NNN-N`. Aplica a mesma normalização do `is_valid`.

**Argumentos**

* `code (str)`: Código de 4 dígitos

**Retorna**

* `str | None`: Descrição correspondente ou `None` se o código for inválido ou inexistente.

**Exemplo**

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

> **Obsoleta**: continua funcionando, mas em código novo use
> [get_legal_natures](#get_legal_natures).

Retorna uma cópia do dicionário completo `{codigo: descricao}`.

**Retorna**

* `dict[str, str]`: Mapeamento de todos os códigos para suas descrições.

**Exemplo**

```python
>>> from brutils import legal_nature 
>>> data = legal_nature.list_all()
>>> len(data) > 0               
True
>>> data["2062"]                 
'Sociedade Empresária Limitada'
```

### format_legal_nature

Formata um código de natureza jurídica.

Argumentos:

- code (str ou int): O código.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_legal_nature
>>> format_legal_nature("2062")
'206-2'
```

### parse_legal_nature

Remove os caracteres de formatação de um código de natureza jurídica e retorna
só os dígitos.

Argumentos:

- code (str ou int): O código.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_legal_nature
>>> parse_legal_nature("206-2")
'2062'
```

### get_legal_nature

Consulta um código de natureza jurídica.

Um código que não está mais em vigor tem "legacy" True e, em "current_code", o
que o substituiu.

Argumentos:

- code (str ou int): O código.

Retorna:

- LegalNature ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Obtém todas as naturezas jurídicas de uma categoria CONCLA.

Argumentos:

- category (str ou int): A categoria, de 1 a 5.
- include_legacy (bool, opcional): Se deve incluir os códigos que não estão
  mais em vigor. O padrão é False.

Retorna:

- list[LegalNature]: A lista, vazia se nada for encontrado.

Exemplo:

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

Gera um código de natureza jurídica aleatório e válido.

Retorna:

- str: Um valor aleatório e válido.

Exemplo:

```python
>>> from brutils import generate_legal_nature
>>> generate_legal_nature()
"2062"
```

### get_legal_natures

Obtém todas as naturezas jurídicas.

Argumentos:

- include_legacy (bool, opcional): Se inclui os códigos que não estão mais em
  vigor. O padrão é False.

Retorna:

- dict[str, str]: A descrição de cada código.

Exemplo:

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

Formata um código CBO com a máscara `NNNN-NN`.

Argumentos:

- cbo (str ou int): O código CBO.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_cbo
>>> format_cbo("212405")
'2124-05'
```

### parse_cbo

Remove os caracteres de formatação de um código CBO e retorna só os dígitos.

Argumentos:

- cbo (str ou int): O código CBO.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cbo
>>> parse_cbo("2124-05")
'212405'
```

### is_valid_cbo

Verifica se um código CBO existe na tabela oficial CBO 2002.

Argumentos:

- cbo (str ou int): O código CBO.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cbo
>>> is_valid_cbo("2124-05")
True
>>> is_valid_cbo("0000-00")
False
```

### get_cbo

Consulta um código CBO na tabela oficial CBO 2002.

Argumentos:

- cbo (str ou int): O código CBO.

Retorna:

- Cbo ou None: Os dados, ou None se o valor for inválido ou não for encontrado.

Exemplo:

```python
>>> from brutils import get_cbo
>>> get_cbo("2124-05")
{'code': '212405',
 'description': 'Analista de desenvolvimento de sistemas'}
```

## CEST

### format_cest

Formata um CEST como `NN.NNN.NN`.

Argumentos:

- cest (str ou int): O CEST.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_cest
>>> format_cest("0100100")
'01.001.00'
```

### parse_cest

Remove os caracteres de formatação de um CEST e retorna só os dígitos.

Argumentos:

- cest (str ou int): O CEST.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cest
>>> parse_cest("01.001.00")
'0100100'
```

### is_valid_cest

Verifica se um CEST está vigente.

Argumentos:

- cest (str ou int): O CEST.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cest
>>> is_valid_cest("01.001.00")
True
>>> is_valid_cest("99.999.99")
False
```

### get_cest

Consulta um CEST no Convênio ICMS 142/18.

Argumentos:

- cest (str ou int): O CEST.

Retorna:

- Cest ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

```python
>>> from brutils import get_cest
>>> get_cest("05.001.00")
{'code': '0500100', 'description': 'Cimento', 'segment': 'Cimentos'}
```

## CFOP

### format_cfop

Formata um código CFOP com a máscara `N.NNN`.

Argumentos:

- cfop (str ou int): O código CFOP.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_cfop
>>> format_cfop("5102")
'5.102'
```

### parse_cfop

Remove os caracteres de formatação de um código CFOP e retorna só os dígitos.

Argumentos:

- cfop (str ou int): O código CFOP.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cfop
>>> parse_cfop("5.102")
'5102'
```

### is_valid_cfop

Verifica se um código CFOP existe na tabela oficial.

Argumentos:

- cfop (str ou int): O código CFOP.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cfop
>>> is_valid_cfop("5.102")
True
>>> is_valid_cfop("5.100")
False
```

### get_cfop

Consulta um código CFOP na tabela oficial.

Argumentos:

- cfop (str ou int): O código CFOP.

Retorna:

- Cfop ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Formata um código CID-10.

Argumentos:

- cid10 (str): O código CID-10.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_cid10
>>> format_cid10("A000")
'A00.0'
```

### parse_cid10

Remove a formatação de um código CID-10.

Argumentos:

- cid10 (str): O código CID-10.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cid10
>>> parse_cid10("A00.0")
'A000'
```

### is_valid_cid10

Verifica se um código CID-10 existe nas tabelas oficiais do DATASUS.

Argumentos:

- cid10 (str): O código CID-10.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cid10
>>> is_valid_cid10("A00.0")
True
>>> is_valid_cid10("A00.5")
False
```

### get_cid10

Consulta um código CID-10 e retorna a descrição oficial.

Argumentos:

- cid10 (str): O código CID-10.

Retorna:

- Cid10 ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

```python
>>> from brutils import get_cid10
>>> get_cid10("A00.0")
{'code': 'A000',
 'description': 'Cólera devida a Vibrio cholerae 01, biótipo '
                'cholerae'}
```

## CNAE

### format_cnae

Formata um código de subclasse CNAE.

Argumentos:

- cnae (str ou int): O código de subclasse CNAE.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_cnae
>>> format_cnae("6201501")
'6201-5/01'
```

### parse_cnae

Remove os caracteres de formatação de um código CNAE e retorna só os dígitos.

Argumentos:

- cnae (str ou int): O código de subclasse CNAE.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_cnae
>>> parse_cnae("6201-5/01")
'6201501'
```

### is_valid_cnae

Verifica se um código de subclasse CNAE existe na tabela oficial
CNAE-Subclasses 2.3.

Argumentos:

- cnae (str ou int): O código de subclasse CNAE.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cnae
>>> is_valid_cnae("6201-5/01")
True
>>> is_valid_cnae("6201-5/99")
False
```

### get_cnae

Consulta um código de subclasse CNAE na tabela oficial CNAE-Subclasses 2.3.

Argumentos:

- cnae (str ou int): O código de subclasse CNAE.

Retorna:

- Cnae ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

```python
>>> from brutils import get_cnae
>>> get_cnae("6201-5/01")
{'code': '6201501',
 'description': 'DESENVOLVIMENTO DE PROGRAMAS DE COMPUTADOR SOB '
                'ENCOMENDA'}
```

## NBS

### format_nbs

Formata um código NBS.

Argumentos:

- nbs (str ou int): O código NBS.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_nbs
>>> format_nbs("101011100")
'1.0101.11.00'
```

### parse_nbs

Remove os caracteres de formatação de um código NBS e retorna só os dígitos.

Argumentos:

- nbs (str ou int): O código NBS.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_nbs
>>> parse_nbs("1.0101.11.00")
'101011100'
```

### is_valid_nbs

Verifica se um código NBS existe na tabela oficial NBS 2.0.

Argumentos:

- nbs (str ou int): O código NBS.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_nbs
>>> is_valid_nbs("1.0101.11.00")
True
>>> is_valid_nbs("9.9999.99.99")
False
```

### get_nbs

Consulta um código NBS na tabela oficial NBS 2.0.

Argumentos:

- nbs (str ou int): O código NBS.

Retorna:

- Nbs ou None: Os dados, ou None se o valor for inválido ou não for encontrado.

Exemplo:

```python
>>> from brutils import get_nbs
>>> get_nbs("1.0101.12.00")
{'code': '101011200',
 'description': 'Serviços de construção de edificações '
                'residenciais com mais de dois pavimentos'}
```

## NCM

### format_ncm

Formata um código NCM.

Argumentos:

- ncm (str ou int): O código NCM.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_ncm
>>> format_ncm("84713012")
'8471.30.12'
```

### parse_ncm

Remove os caracteres de formatação de um código NCM e retorna só os dígitos.

Argumentos:

- ncm (str ou int): O código NCM.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_ncm
>>> parse_ncm("8471.30.12")
'84713012'
```

### is_valid_ncm

Verifica se um código NCM existe na tabela oficial.

Argumentos:

- ncm (str ou int): O código NCM.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_ncm
>>> is_valid_ncm("8471.30.12")
True
>>> is_valid_ncm("9999.99.99")
False
```

## Lista de Serviços

### is_valid_service_item

Verifica se um valor é um subitem vigente da lista de serviços da LC 116/2003.

Argumentos:

- service_item (str ou int): O subitem da lista de serviços, como "1.01".

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_service_item
>>> is_valid_service_item("1.01")
True
>>> is_valid_service_item("1.99")
False
```

### get_service_item

Consulta um subitem da lista de serviços da LC 116/2003.

Argumentos:

- service_item (str ou int): O subitem da lista de serviços, como "1.01".

Retorna:

- ServiceItem ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

```python
>>> from brutils import get_service_item
>>> get_service_item("1.01")
{'code': '1.01',
 'description': 'Análise e desenvolvimento de sistemas.'}
```

## RENAVAM

### is_valid_renavam

Valida se os dígitos de verificação do RENAVAM fornecido
correspondem aos seus 10 dígitos iniciais. Esta função não verifica a existência do veículo;
ela apenas valida o formato da string e o dígito verificador.

Argumentos:

- renavam (str): O RENAVAM a ser validado, uma string de 11 dígitos.

Retorna:

- bool: Verdadeiro se o RENAVAM for válido  
  Falso caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_renavam
>>> is_valid_renavam("86769597308")
True
>>> is_valid_renavam("12345678901")
False
```

### generate_renavam

Gera um número RENAVAM aleatório e válido.

Retorna:

- str: Um valor aleatório e válido.

Exemplo:

```python
>>> from brutils import generate_renavam
>>> generate_renavam()
"72028649661"
```

## cClassTrib

### is_valid_class_trib

Verifica se um cClassTrib existe na tabela oficial, opcionalmente junto com o
seu CST-IBS/CBS.

Argumentos:

- class_trib (str ou int): O código cClassTrib.
- cst (str ou int, opcional): O CST-IBS/CBS a que o código deve pertencer. Sem
  ele qualquer CST é aceito, e None é inválido.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_class_trib
>>> is_valid_class_trib("200001")
True
>>> is_valid_class_trib("200001", cst="000")
False
```

### get_class_trib

Consulta um cClassTrib na tabela oficial.

Argumentos:

- class_trib (str ou int): O código cClassTrib.

Retorna:

- ClassTrib ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

Verifica se um código CSOSN é válido.

Argumentos:

- csosn (str ou int): O código CSOSN.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_csosn
>>> is_valid_csosn("101")
True
>>> is_valid_csosn("104")
False
```

## CST

### is_valid_cst

Verifica se um código CST é válido para um tributo.

Argumentos:

- cst (str ou int): O código CST.
- tax (str, opcional): "icms", "ipi", "pis" ou "cofins". Por padrão aceita os
  códigos de qualquer um deles.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cst
>>> is_valid_cst("110")
True
>>> is_valid_cst("49", tax="icms")
False
```

## CST IBS/CBS

### is_valid_cst_ibs_cbs

Verifica se um CST-IBS/CBS existe na tabela oficial.

Argumentos:

- cst (str ou int): O código CST-IBS/CBS.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_cst_ibs_cbs
>>> is_valid_cst_ibs_cbs("410")
True
>>> is_valid_cst_ibs_cbs("999")
False
```

### get_cst_ibs_cbs

Consulta um CST-IBS/CBS na tabela oficial.

Argumentos:

- cst (str ou int): O código CST-IBS/CBS.

Retorna:

- CstIbsCbs ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

```python
>>> from brutils import get_cst_ibs_cbs
>>> get_cst_ibs_cbs("410")
{'code': '410', 'description': 'Imunidade e não incidência'}
```

## Chave de NF-e

### format_nfe_key

Formata uma chave de acesso de DF-e (Documento Fiscal eletrônico) em grupos de
4 caracteres separados por espaços.

Argumentos:

- nfe_key (str): A chave de acesso.
- pad (bool, opcional): Se deve completar com zeros à esquerda. O padrão é
  False.

Retorna:

- str: O valor formatado, "" se não houver o que formatar.

Exemplo:

```python
>>> from brutils import format_nfe_key
>>> format_nfe_key("35170458716523000119550010000000121000123458")
'3517 0458 7165 2300 0119 5500 1000 0000 1210 0012 3458'
```

### parse_nfe_key

Remove os caracteres de formatação de uma chave de acesso de DF-e (Documento
Fiscal eletrônico) e retorna os caracteres da chave.

Argumentos:

- nfe_key (str ou int): A chave de acesso.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_nfe_key
>>> parse_nfe_key("NFe35170458716523000119550010000000121000123458")
'35170458716523000119550010000000121000123458'
```

### is_valid_nfe_key

Verifica se uma chave de acesso de DF-e (Documento Fiscal eletrônico) é válida.

Aceita as chaves de NF-e, NFC-e, CT-e, CT-e OS, MDF-e, BP-e, GTV-e, NF3e e
NFCom.

Argumentos:

- nfe_key (str): A chave de acesso.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

```python
>>> from brutils import is_valid_nfe_key
>>> is_valid_nfe_key("35170458716523000119550010000000121000123458")
True
>>> is_valid_nfe_key("35170458716523000119550010000000121000123459")
False
```

### get_nfe_key_info

Decompõe uma chave de acesso de DF-e (Documento Fiscal eletrônico) em seus
campos.

Argumentos:

- nfe_key (str): A chave de acesso.

Retorna:

- NfeKeyInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

## Chave de NFS-e

### parse_nfse_key

Remove os caracteres de formatação da chave de acesso de uma NFS-e nacional.

Argumentos:

- nfse_key (str ou int): A chave de acesso.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_nfse_key
>>> parse_nfse_key(
...     "NFS35503082258716523000119000000000001226011357924683",
... )
'35503082258716523000119000000000001226011357924683'
```

### is_valid_nfse_key

Verifica se a chave de acesso de uma NFS-e nacional é válida.

Argumentos:

- nfse_key (str): A chave de acesso.

Retorna:

- bool: True se for válido, False caso contrário.

Exemplo:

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

Decompõe a chave de acesso de uma NFS-e nacional em seus campos.

Argumentos:

- nfse_key (str): A chave de acesso.

Retorna:

- NfseKeyInfo ou None: Os dados, ou None se o valor for inválido ou não for
  encontrado.

Exemplo:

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

## Passaporte

### is_valid_passport

Verifica se um número de passaporte brasileiro é válido.

Para ser considerado válido, a entrada deve ser uma string contendo exatamente dois caracteres alfabéticos seguidos de exatamente seis dígitos numéricos.

Esta função não verifica se a entrada é um número de passaporte real, pois não existem dígitos verificadores para o passaporte brasileiro.

Argumentos:
- passport (str): A string contendo o número do passaporte a ser verificado.

Retorna:
- bool: True se o número do passaporte for válido (2 letras seguidas de 6 dígitos). False caso contrário.

Exemplo: 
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

Formata um número de passaporte brasileiro para exibição.

Esta função recebe uma string representando um número de passaporte válido e o retorna formatado (maiúsculas, sem símbolos).

Argumentos:
- passport (str | None): Um número de passaporte brasileiro (minúsculas ou maiúsculas, possivelmente incluindo símbolos)

Retorna:
- str: O número do passaporte formatado (maiúsculas, sem símbolos) ou None se a entrada for inválida

Exemplo:
```python
>>> from brutils import format_passport
>>> format_passport("Ab123456")
AB123456
>>> format_passport("Ab-123456")
AB123456
>>> format_passport("111111")
None
```
### remove_symbols_passport

Remove símbolos ('-', '.' e espaços em branco) de um número de passaporte.

Esta função recebe uma string com um número de passaporte como entrada e remove todas as ocorrências dos caracteres '.', '-' e espaço em branco.

Argumentos:
- passport (str): A string contendo um número de passaporte

Retorna:
- str: O número do passaporte com hífens (-), pontos (.) e espaços em branco ( ) removidos.

Exemplo:
```python 
>>> from brutils import remove_symbols_passport
>>> remove_symbols_passport("Ab123456")
Ab123456
>>> remove_symbols_passport("Ab-123456")
Ab123456
>>> remove_symbols_passport("Ab -. 123456")
Ab123456
```
### generate_passport

Gera uma string com um número de passaporte brasileiro válido aleatório.

Esta função gera uma string com um número de passaporte brasileiro aleatório.

Retorna:
- str: Uma string com um número de passaporte válido aleatório.

Exemplo:
```python 
>>> from brutils import generate_passport
>>> generate_passport()
"RY393097"
>>> generate_passport()
"ZS840088"
```

### parse_passport

Remove os caracteres não alfanuméricos de um número de passaporte, converte-o
para maiúsculas e limita-o a 8 caracteres.

Argumentos:

- passport (str): O número do passaporte.

Retorna:

- str: O valor sem formatação, "" se não sobrar nada.

Exemplo:

```python
>>> from brutils import parse_passport
>>> parse_passport("ab-123.456")
'AB123456'
```

# Novos Utilitários e Reportar Bugs

Caso queira sugerir novas funcionalidades ou reportar bugs, basta criar
uma nova [issue][github-issues] e iremos lhe responder por lá!

(Para saber mais sobre github issues, confira a [documentação oficial do GitHub][github-issues-doc]).

# Dúvidas? Ideias?

Dúvidas de como utilizar a biblioteca? Novas ideias para o projeto?
Quer compartilhar algo com a gente? Fique à vontade para criar um tópico no nosso
[Discussions][github-discussions] que iremos interagir por lá!

(Para saber mais sobre github discussions, confira a
[documentação oficial do GitHub][github-discussions-doc]).

# Contribuindo com o Código do Projeto

Sua colaboração é sempre muito bem-vinda! Preparamos o arquivo [CONTRIBUTING.md][contributing] para
te ajudar nos primeiros passos. Lá você encontrará toda a informação necessária para contribuir com
o projeto. Não hesite em nos perguntar utilizando o [GitHub Discussions][github-discussions] caso
haja qualquer dificuldade ou dúvida. Toda ajuda conta!

Vamos construir juntos! 🚀🚀

[contributing]: CONTRIBUTING.md
[github-discussions-doc]: https://docs.github.com/pt/discussions
[github-discussions]: https://github.com/brazilian-utils/brutils-python/discussions
[github-issues-doc]: https://docs.github.com/pt/issues/tracking-your-work-with-issues/creating-an-issue
[github-issues]: https://github.com/brazilian-utils/brutils-python/issues

## ❤️ Quem já Contribuiu

<a href="https://github.com/brazilian-utils/brutils-python/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=brazilian-utils/brutils-python" />
</a></br></br>

_Feito por [contrib.rocks](https://contrib.rocks)._
