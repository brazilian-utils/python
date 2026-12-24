# Migrating from version 2 to 3

Version 3 aligns the behavior of this library with the [JavaScript version](https://github.com/brazilian-utils/javascript), which follows the same contract in every language. Each section shows what changes and how to keep the previous result.

## Formatting documents

`format_cpf`, `format_cnpj`, `format_pis`, `format_voter_id`, `format_cep`, `format_legal_process` and `format_passport` no longer validate the value. They accept symbols (and integers, except for the passport), format an incomplete value as far as it goes and return `""` when there is nothing to format. They used to return `None` for an invalid value.

| Call | 2.x | 3.0 |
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

To keep the `None` result, validate first. With an alphanumeric CNPJ, use `version=2` in both calls:

```python
format_cpf(cpf) if is_valid_cpf(cpf) else None
```

## Validating documents

The validators accept the value with symbols. `is_valid_cep` and `is_valid_renavam` also accept integers, and `is_valid_renavam` accepts the old 9-digit numbers.

| Call | 2.x | 3.0 |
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

If your code needs digits only, normalize the value with the `parse_*` function before storing it:

```python
cpf = parse_cpf(cpf) if is_valid_cpf(cpf) else None
```

## Values that are no longer valid

An alphanumeric CNPJ needs `version=2`. Letters in a CNH, symbols outside the groups of a legal process, a PIS with every digit the same and a voter ID with 13 digits are refused.

| Call | 2.x | 3.0 |
| --- | --- | --- |
| `is_valid_cnpj("12ABC34501DE35")` | `True` | `False` |
| `is_valid_cnh("A09770304734")` | `True` | `False` |
| `is_valid_pis("00000000000")` | `True` | `False` |
| `is_valid_voter_id("3244567800167")` | `True` | `False` |
| `is_valid_legal_process("-00020802520125150049")` | `True` | `False` |

To accept both types of CNPJ:

```python
is_valid_cnpj(cnpj, version=2)
```

## `generate_cnpj`

The parameters changed from `(branch=1, alphanumeric=False)` to `(version=1, branch=None)`. With no `branch`, the branch is now random, and only integers from 1 to 9999 are accepted.

| Call | 2.x | 3.0 |
| --- | --- | --- |
| `generate_cnpj()` | branch `0001` | random branch |
| `generate_cnpj(1234)` | branch `1234` | random branch |
| `generate_cnpj(alphanumeric=True)` | alphanumeric CNPJ | `TypeError` |
| `generate_cnpj(branch="AB12", alphanumeric=True)` | branch `AB12` | `TypeError` |

Change the calls like this:

```python
# generate_cnpj()
generate_cnpj(branch=1)

# generate_cnpj(1234)
generate_cnpj(branch=1234)

# generate_cnpj(alphanumeric=True)
generate_cnpj(version=2, branch=1)
```

## License plates and other generators

`format_license_plate` and `convert_license_plate_to_mercosul` return `""` instead of `None`. `generate_license_plate` with an unknown format generates a Mercosul plate, and `generate_voter_id` with an unknown code generates a voter ID from abroad (`ZZ`).

| Call | 2.x | 3.0 |
| --- | --- | --- |
| `format_license_plate("ABCD123")` | `None` | `''` |
| `format_license_plate("abc12")` | `None` | `'ABC-12'` |
| `convert_license_plate_to_mercosul("ABC1D23")` | `None` | `''` |
| `convert_license_plate_to_mercosul("ABC-1234")` | `None` | `'ABC1C34'` |
| `get_format_license_plate("ABC-1D23")` | `None` | `'LLLNLNN'` |
| `generate_license_plate("invalid")` | `None` | Mercosul plate |
| `generate_license_plate("lllnnnn")` | old plate | Mercosul plate |
| `generate_voter_id("XX")` | `None` | voter ID from abroad |
