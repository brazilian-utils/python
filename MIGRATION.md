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

Para aceitar os dois tipos de CNPJ:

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
