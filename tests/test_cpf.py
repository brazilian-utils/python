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


class TestIsValidCPF(TestCase):
    def test_symbols(self):
        for cpf in (
            "821.785.374-64",
            " 821 785 374 64 ",
            "821785374-64",
            "821/785.374--64",
        ):
            with self.subTest(cpf=cpf):
                self.assertIs(is_valid(cpf), True)

    def test_invalid_symbols(self):
        for cpf in ("8217.85.374-64", "821.785.374-64a", "821_785_374_64", ""):
            with self.subTest(cpf=cpf):
                self.assertIs(is_valid(cpf), False)


class TestFormatCPF(TestCase):
    def test_format_cpf(self):
        self.assertEqual(format_cpf("82178537464"), "821.785.374-64")
        self.assertEqual(format_cpf("821.785.374-64"), "821.785.374-64")
        self.assertEqual(format_cpf(82178537464), "821.785.374-64")
        self.assertEqual(format_cpf("82178537464999"), "821.785.374-64")

    def test_incomplete(self):
        self.assertEqual(format_cpf("191"), "191")
        self.assertEqual(format_cpf("1911"), "191.1")

    def test_nothing_to_format(self):
        for value in ("", "abc", None, -1, 1.5, True):
            with self.subTest(value=value):
                self.assertEqual(format_cpf(value), "")
                self.assertEqual(format_cpf(value, pad=True), "")

    def test_pad(self):
        self.assertEqual(format_cpf("191", pad=True), "000.000.001-91")
        self.assertEqual(format_cpf(191, pad=True), "000.000.001-91")

    def test_ignores_digits_that_are_not_ascii(self):
        for digit in ("²", "٠", "１"):
            for value in (digit, f"{digit}0100", f"{digit}2178537464"):
                self.assertIs(is_valid(value), False)
                self.assertIs(format_cpf(value).isascii(), True)
                self.assertIs(format_cpf(value, pad=True).isascii(), True)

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
