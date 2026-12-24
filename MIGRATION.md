# Migração da versão 2 para a 3

A versão 3 alinha o comportamento desta biblioteca com o da [versão JavaScript](https://github.com/brazilian-utils/javascript), que segue o mesmo contrato em todas as linguagens. Cada seção mostra o que muda e como manter o resultado anterior.

## Formatação de documentos

`format_cpf`, `format_cnpj`, `format_pis`, `format_voter_id`, `format_cep`, `format_legal_process` e `format_passport` não validam mais o valor. Elas aceitam símbolos (e números inteiros, exceto no passaporte), formatam um valor incompleto até onde ele vai e retornam `""` quando não há o que formatar. Antes elas retornavam `None` para um valor inválido.

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `format_cpf("11122233344")` | `None` | `'111.222.333-44'` |
| `format_cpf("821785")` | `None` | `'821.785'` |
| `format_cpf("821.785.374-64")` | `None` | `'821.785.374-64'` |
| `format_cpf("")` | `None` | `''` |
| `format_cnpj("00111222000133")` | `None` | `'00.111.222/0001-33'` |
| `format_cnpj("12ABC34501DE35")` | `'12.ABC.345/01DE-35'` | `'12.345.013/5'` |
| `format_pis("12345678901")` | `None` | `'123.45678.90-1'` |
| `format_voter_id("123456789012")` | `None` | `'1234 5678 90 12'` |
| `format_cep("0131020")` | `None` | `'01310-20'` |
| `format_legal_process("0002080")` | `None` | `'0002080'` |
| `format_passport("ab12")` | `None` | `'AB12'` |

Para manter o resultado `None`, valide antes. No CNPJ alfanumérico, use `version=2` nas duas chamadas:

```python
format_cpf(cpf) if is_valid_cpf(cpf) else None
```

## Validação de documentos

Os validadores aceitam o valor com símbolos. `is_valid_cep` e `is_valid_renavam` também aceitam inteiros, e `is_valid_renavam` aceita os números antigos, de 9 dígitos.

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `is_valid_cpf("821.785.374-64")` | `False` | `True` |
| `is_valid_cnpj("03.560.714/0001-42")` | `False` | `True` |
| `is_valid_cep("01310-200")` | `False` | `True` |
| `is_valid_pis("120.38619.49-4")` | `False` | `True` |
| `is_valid_voter_id("6908 4709 28 28")` | `False` | `True` |
| `is_valid_passport("ab-123456")` | `False` | `True` |
| `is_valid_renavam("0063988496-2")` | `False` | `True` |
| `is_valid_renavam(639884962)` | `False` | `True` |
| `is_valid_license_plate("ABC-1234")` | `False` | `True` |

Se o seu código depende de receber só dígitos, normalize o valor com a função `parse_*` antes de guardar:

```python
cpf = parse_cpf(cpf) if is_valid_cpf(cpf) else None
```

## Valores que deixam de ser válidos

O CNPJ alfanumérico precisa de `version=2`. Letras no meio de uma CNH, símbolos fora dos grupos de um processo judicial, PIS com todos os dígitos iguais e título de eleitor com 13 dígitos são recusados.

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `is_valid_cnpj("12ABC34501DE35")` | `True` | `False` |
| `is_valid_cnh("A09770304734")` | `True` | `False` |
| `is_valid_pis("00000000000")` | `True` | `False` |
| `is_valid_voter_id("3244567800167")` | `True` | `False` |
| `is_valid_legal_process("-00020802520125150049")` | `True` | `False` |

Para aceitar os dois tipos de CNPJ (a última 2.x já aceita `version`):

```python
is_valid_cnpj(cnpj, version=2)
```

## `generate_cnpj`

Os parâmetros mudaram de `(branch=1, alphanumeric=False)` para `(version=1, branch=None)`. Sem `branch`, a filial agora é aleatória, e só inteiros de 1 a 9999 são aceitos.

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `generate_cnpj()` | filial `0001` | filial aleatória |
| `generate_cnpj(1234)` | filial `1234` | filial aleatória |
| `generate_cnpj(alphanumeric=True)` | CNPJ alfanumérico | `TypeError` |
| `generate_cnpj(branch="AB12", alphanumeric=True)` | filial `AB12` | `TypeError` |

Troque as chamadas assim:

```python
# generate_cnpj()
generate_cnpj(branch=1)

# generate_cnpj(1234)
generate_cnpj(branch=1234)

# generate_cnpj(alphanumeric=True)
generate_cnpj(version=2, branch=1)
```

## Placas e outros geradores

`format_license_plate` e `convert_license_plate_to_mercosul` retornam `""` no lugar de `None`. `generate_license_plate` com um formato desconhecido gera uma placa Mercosul, e `generate_voter_id` com uma sigla desconhecida gera um título do exterior (`ZZ`).

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `format_license_plate("ABCD123")` | `None` | `''` |
| `format_license_plate("abc12")` | `None` | `'ABC-12'` |
| `convert_license_plate_to_mercosul("ABC1D23")` | `None` | `''` |
| `convert_license_plate_to_mercosul("ABC-1234")` | `None` | `'ABC1C34'` |
| `get_format_license_plate("ABC-1D23")` | `None` | `'LLLNLNN'` |
| `generate_license_plate("invalid")` | `None` | placa Mercosul |
| `generate_license_plate("lllnnnn")` | placa antiga | placa Mercosul |
| `generate_voter_id("XX")` | `None` | título do exterior |

## Telefone

`format_phone` não valida mais o número e aceita símbolos e o código do país. Sem `mask`, ela formata o número sem o DDD. Quando não há o que formatar, ela retorna `""`. `is_valid_phone` aceita símbolos e o código do país, confere se o DDD existe e aceita os números iniciados por 6 (fixo), 7 e 8 (celular).

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `format_phone("994029275")` | `None` | `'99402-9275'` |
| `format_phone("11994029275")` | `'(11)99402-9275'` | `'11994-0292'` |
| `format_phone("1635014415")` | `'(16)3501-4415'` | `'16350-1441'` |
| `format_phone("333333")` | `None` | `'33333-3'` |
| `format_phone("")` | `None` | `''` |
| `is_valid_phone("(11) 99402-9275")` | `False` | `True` |
| `is_valid_phone("+55 11 99402-9275")` | `False` | `True` |
| `is_valid_phone(11994029275)` | `False` | `True` |
| `is_valid_phone("1163014415")` | `False` | `True` |
| `is_valid_phone("11812345678")` | `False` | `True` |
| `is_valid_phone("2338814933")` | `True` | `False` |
| `is_valid_phone("11994029275", "other")` | `True` | `False` |

O parâmetro `type` de `is_valid_phone` virou `accept`, que recebe um tipo ou uma lista. Só muda a chamada pelo nome:

```python
is_valid_phone(phone, "mobile")  # 2.x, 3.0
is_valid_phone(phone, accept="mobile")  # 3.0
```

Para formatar um número com DDD, use a máscara `nanp`. A última 2.x já aceita `mask`, então dá para trocar antes de atualizar. O resultado tem um espaço depois do DDD:

```python
format_phone("11994029275", mask="nanp")  # '(11) 99402-9275'
```

## Moeda

`format_currency` não coloca mais `R$` por padrão, o sinal vem antes do símbolo e o arredondamento de um empate é para longe do zero. Strings podem estar no formato brasileiro, e um texto sem dígitos vale zero. Um valor que não é um número finito retorna `""` no lugar de `None`.

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `format_currency(1259.03)` | `'R$ 1.259,03'` | `'1.259,03'` |
| `format_currency(-1259.03, symbol=True)` | `'R$ -1.259,03'` | `'-R$ 1.259,03'` |
| `format_currency(0.125)` | `'R$ 0,12'` | `'0,13'` |
| `format_currency("R$ 1.234,56")` | `None` | `'1.234,56'` |
| `format_currency("1.234")` | `'R$ 1,23'` | `'1.234,00'` |
| `format_currency("abc")` | `None` | `'0,00'` |
| `format_currency(None)` | `None` | `'0,00'` |
| `format_currency(float("inf"))` | `'R$ Infinity'` | `''` |

Para manter o símbolo:

```python
format_currency(1259.03, symbol=True)  # 'R$ 1.259,03'
```

## E-mail e natureza jurídica

`is_valid_email` segue limites de tamanho e recusa pontos seguidos, ponto no fim da parte local, `%` e domínios com hífen nas pontas. Ela passa a aceitar apóstrofo e domínios internacionalizados (`xn--`). `is_valid_legal_nature` aceita inteiros e recusa caracteres fora do formato.

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `is_valid_email("joao..silva@example.com")` | `True` | `False` |
| `is_valid_email("joao%silva@example.com")` | `True` | `False` |
| `is_valid_email("joao@example-.com")` | `True` | `False` |
| `is_valid_email("d'avila@example.com")` | `False` | `True` |
| `is_valid_email("joao@example.xn--p1ai")` | `False` | `True` |
| `is_valid_legal_nature(2062)` | `False` | `True` |
| `is_valid_legal_nature("2062a")` | `True` | `False` |

## Feriados

`is_holiday` usa a mesma tabela de `get_holidays`: inclui os feriados facultativos e religiosos, como o Carnaval, e vai de 1900 a 2099. Ela aceita `date` além de `datetime` e a sigla em minúsculas, e retorna `False` no lugar de `None` para um valor inválido.

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `is_holiday(date(2024, 1, 1))` | `None` | `True` |
| `is_holiday(datetime(2024, 2, 13))` | `False` | `True` |
| `is_holiday(datetime(2024, 1, 1), uf="XX")` | `None` | `False` |
| `is_holiday(datetime(2024, 1, 1), uf=None)` | `True` | `False` |
| `is_holiday(None)` | `None` | `False` |
| `is_holiday(datetime(2100, 12, 25))` | `True` | `False` |

Para contar só os feriados nacionais e estaduais:

```python
any(
    holiday["date"] == day and holiday["type"] in ("national", "state")
    for holiday in get_holidays(day.year, uf)
)
```

## Municípios

`get_municipality_by_code` e `get_code_by_municipality_name` não acessam mais a rede: usam a tabela do pacote. `get_municipality_by_code` retorna um dicionário no lugar de uma tupla.

| Chamada | 2.x | 3.0 |
| --- | --- | --- |
| `get_municipality_by_code("3550308")` | `('São Paulo', 'SP')` | `{'code': '3550308', 'name': 'São Paulo', 'state_code': 'SP'}` |
| `get_code_by_municipality_name("sao  paulo", "SP")` | `None` | `'3550308'` |

Para manter a tupla:

```python
municipality = get_municipality_by_code("3550308")
name, uf = municipality["name"], municipality["state_code"]
```
