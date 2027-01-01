from unittest import TestCase, main
from unittest.mock import patch

from brutils import generate_cpf, get_cpf_info, is_valid_cpf
from brutils.cpf import (
    _checksum,
    _hashdigit,
    display,
    format_cpf,
    generate,
    is_valid,
    remove_symbols,
    sieve,
    validate,
)
from brutils.data.enums import UF


class TestCPF(TestCase):
    def test_sieve(self):
        self.assertEqual(sieve("00000000000"), "00000000000")
        self.assertEqual(sieve("123.456.789-10"), "12345678910")
        self.assertEqual(sieve("134..2435.-1892.-"), "13424351892")
        self.assertEqual(sieve("abc1230916*!*&#"), "abc1230916*!*&#")
        self.assertEqual(
            sieve("ab.c1.--.2-309.-1-.6-.*.-!*&#"), "abc1230916*!*&#"
        )
        self.assertEqual(sieve("...---..."), "")

    def test_display(self):
        self.assertEqual(display("00000000011"), "000.000.000-11")
        self.assertIsNone(display("00000000000"))
        self.assertIsNone(display("0000000000a"))
        self.assertIsNone(display("000000000000"))

    def test_validate(self):
        self.assertIs(validate("52513127765"), True)
        self.assertIs(validate("52599927765"), True)
        self.assertIs(validate("00000000000"), False)

    def test_is_valid(self):
        # When cpf is not string, returns False
        self.assertIs(is_valid(1), False)

        # When cpf's len is different of 11, returns False
        self.assertIs(is_valid("1"), False)

        # When cpf does not contain only digits, returns False
        self.assertIs(is_valid("1112223334-"), False)

        # When CPF has only the same digit, returns false
        self.assertIs(is_valid("11111111111"), False)

        # When rest_1 is lt 2 and the 10th digit is not 0, returns False
        self.assertIs(is_valid("11111111215"), False)

        # When rest_1 is gte 2 and the 10th digit is not (11 - rest), returns
        # False
        self.assertIs(is_valid("11144477705"), False)

        # When rest_2 is lt 2 and the 11th digit is not 0, returns False
        self.assertIs(is_valid("11111111204"), False)

        # When rest_2 is gte 2 and the 11th digit is not (11 - rest), returns
        # False
        self.assertIs(is_valid("11144477732"), False)

        # When cpf is valid
        self.assertIs(is_valid("11144477735"), True)
        self.assertIs(is_valid("11111111200"), True)

    def test_generate(self):
        for _ in range(10_000):
            self.assertIs(validate(generate()), True)
            self.assertIsNotNone(display(generate()))

    def test__hashdigit(self):
        self.assertEqual(_hashdigit("000000000", 10), 0)
        self.assertEqual(_hashdigit("0000000000", 11), 0)
        self.assertEqual(_hashdigit("52513127765", 10), 6)
        self.assertEqual(_hashdigit("52513127765", 11), 5)

    def test_checksum(self):
        self.assertEqual(_checksum("000000000"), "00")
        self.assertEqual(_checksum("525131277"), "65")


@patch("brutils.cpf.sieve")
class TestRemoveSymbols(TestCase):
    def test_remove_symbols(self, mock_sieve):
        # When call remove_symbols, it calls sieve
        remove_symbols("123.456.789-10")
        mock_sieve.assert_called()


@patch("brutils.cpf.is_valid")
class TestIsValidToFormat(TestCase):
    def test_when_cpf_is_valid_returns_true_to_format(self, mock_is_valid):
        mock_is_valid.return_value = True

        # When cpf is_valid, returns formatted cpf
        self.assertEqual(format_cpf("11144477735"), "111.444.777-35")

        # Checks if function is_valid_cpf is called
        mock_is_valid.assert_called_once_with("11144477735")

    def test_when_cpf_is_not_valid_returns_none(self, mock_is_valid):
        mock_is_valid.return_value = False

        # When cpf isn't valid, returns None
        self.assertIsNone(format_cpf("11144477735"))


class TestFormatCPFOptions(TestCase):
    def test_pad(self):
        self.assertIsNone(format_cpf("191"))
        self.assertEqual(format_cpf("191", pad=True), "000.000.001-91")

    def test_refuses_digits_that_are_not_ascii(self):
        for digit in ("²", "٠", "１"):
            for value in (digit, f"{digit}0100", f"{digit}2178537464"):
                self.assertIs(is_valid(value), False)
                self.assertIsNone(format_cpf(value))
                self.assertIsNone(format_cpf(value, pad=True))

    def test_obfuscate(self):
        self.assertEqual(
            format_cpf("82178537464", obfuscate=True), "***.785.374-**"
        )


class TestGenerateCPFOfAState(TestCase):
    def test_generate_cpf_of_a_state(self):
        for uf in UF.names:
            cpf = generate_cpf(uf.lower())
            self.assertIs(is_valid_cpf(cpf), True)
            self.assertIn(uf, get_cpf_info(cpf)["states"])

        self.assertIs(is_valid_cpf(generate_cpf("XX")), True)

    def test_never_repeats_a_single_digit(self):
        cases = (
            (None, 111111111, 123456789, "123456789"),
            ("DF", 11111111, 12345678, "123456781"),
            ("SP", 88888888, 12345678, "123456788"),
        )

        for uf, repeated, drawn, base in cases:
            with patch("brutils.cpf.randint", side_effect=[repeated, drawn]):
                cpf = generate_cpf(uf)

            self.assertEqual(cpf[:9], base)
            self.assertIs(is_valid_cpf(cpf), True)


class TestGetCPFInfo(TestCase):
    def test_invalid(self):
        for value in ("", "123", "abc", None, 123):
            self.assertIsNone(get_cpf_info(value))

    def test_every_state_has_a_fiscal_region(self):
        for uf in UF.names:
            self.assertRegex(get_cpf_info(generate_cpf(uf))["base"], r"^\d{8}$")


if __name__ == "__main__":
    main()
