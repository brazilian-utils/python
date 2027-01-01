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

To accept both types of CNPJ (the last 2.x already accepts `version`):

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

## Phone

`format_phone` no longer validates the number and accepts symbols and the country code. Without `mask`, it formats the number without the DDD. When there is nothing to format, it returns `""`. `is_valid_phone` accepts symbols and the country code, checks if the DDD exists and accepts the numbers that start with 6 (landline), 7 and 8 (mobile).

| Call | 2.x | 3.0 |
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

The `type` parameter of `is_valid_phone` is now `accept`, which takes a type or a list. Only the calls by name change:

```python
is_valid_phone(phone, "mobile")  # 2.x, 3.0
is_valid_phone(phone, accept="mobile")  # 3.0
```

To format a number with the DDD, use the `nanp` mask. The last 2.x already accepts `mask`, so you can change it before upgrading. The result has a space after the DDD:

```python
format_phone("11994029275", mask="nanp")  # '(11) 99402-9275'
```

## Currency

`format_currency` no longer adds `R$` by default, the sign comes before the symbol and a tie rounds away from zero. Strings can be in the Brazilian format, and a text without digits is zero. A value that is not a finite number returns `""` instead of `None`.

| Call | 2.x | 3.0 |
| --- | --- | --- |
| `format_currency(1259.03)` | `'R$ 1.259,03'` | `'1.259,03'` |
| `format_currency(-1259.03, symbol=True)` | `'R$ -1.259,03'` | `'-R$ 1.259,03'` |
| `format_currency(0.125)` | `'R$ 0,12'` | `'0,13'` |
| `format_currency("R$ 1.234,56")` | `None` | `'1.234,56'` |
| `format_currency("1.234")` | `'R$ 1,23'` | `'1.234,00'` |
| `format_currency("abc")` | `None` | `'0,00'` |
| `format_currency(None)` | `None` | `'0,00'` |
| `format_currency(float("inf"))` | `'R$ Infinity'` | `''` |

To keep the symbol:

```python
format_currency(1259.03, symbol=True)  # 'R$ 1.259,03'
```

## Email and legal nature

`is_valid_email` follows length limits and refuses consecutive dots, a dot at the end of the local part, `%` and domains with a hyphen at the ends. It now accepts an apostrophe and internationalized domains (`xn--`). `is_valid_legal_nature` accepts integers and refuses characters outside the format.

| Call | 2.x | 3.0 |
| --- | --- | --- |
| `is_valid_email("joao..silva@example.com")` | `True` | `False` |
| `is_valid_email("joao%silva@example.com")` | `True` | `False` |
| `is_valid_email("joao@example-.com")` | `True` | `False` |
| `is_valid_email("d'avila@example.com")` | `False` | `True` |
| `is_valid_email("joao@example.xn--p1ai")` | `False` | `True` |
| `is_valid_legal_nature(2062)` | `False` | `True` |
| `is_valid_legal_nature("2062a")` | `True` | `False` |

## Holidays

`is_holiday` uses the same table as `get_holidays`: it includes the optional and the religious holidays, such as Carnaval, and goes from 1900 to 2099. It accepts `date` as well as `datetime` and a lowercase state code, and returns `False` instead of `None` for an invalid value.

| Call | 2.x | 3.0 |
| --- | --- | --- |
| `is_holiday(date(2024, 1, 1))` | `None` | `True` |
| `is_holiday(datetime(2024, 2, 13))` | `False` | `True` |
| `is_holiday(datetime(2024, 1, 1), uf="XX")` | `None` | `False` |
| `is_holiday(datetime(2024, 1, 1), uf=None)` | `True` | `False` |
| `is_holiday(None)` | `None` | `False` |
| `is_holiday(datetime(2100, 12, 25))` | `True` | `False` |

To count only the national and state holidays:

```python
any(
    holiday["date"] == day and holiday["type"] in ("national", "state")
    for holiday in get_holidays(day.year, uf)
)
```

## Municipalities

`get_municipality_by_code` and `get_code_by_municipality_name` no longer access the network: they use the table in the package. `get_municipality_by_code` returns a dictionary instead of a tuple.

| Call | 2.x | 3.0 |
| --- | --- | --- |
| `get_municipality_by_code("3550308")` | `('São Paulo', 'SP')` | `{'code': '3550308', 'name': 'São Paulo', 'state_code': 'SP'}` |
| `get_code_by_municipality_name("sao  paulo", "SP")` | `None` | `'3550308'` |

To keep the tuple:

```python
municipality = get_municipality_by_code("3550308")
name, uf = municipality["name"], municipality["state_code"]
```
