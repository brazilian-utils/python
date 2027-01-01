import re
from unittest import TestCase, main
from unittest.mock import patch

from brutils import get_cnpj_info
from brutils.cnpj import (
    _checksum,
    _hashdigit,
    display,
    format_cnpj,
    generate,
    is_valid,
    remove_symbols,
    sieve,
    validate,
)


class TestCNPJ(TestCase):
    def test_sieve(self):
        self.assertEqual(sieve("00000000000"), "00000000000")
        self.assertEqual(sieve("12.345.678/0001-90"), "12345678000190")
        self.assertEqual(sieve("134..2435/.-1892.-"), "13424351892")
        self.assertEqual(sieve("abc1230916*!*&#"), "abc1230916*!*&#")
        self.assertEqual(
            sieve("ab.c1.--.2-3/09.-1-./6/-.*.-!*&#"), "abc1230916*!*&#"
        )
        self.assertEqual(sieve("/...---.../"), "")

    def test_display(self):
        self.assertEqual(display("00000000000109"), "00.000.000/0001-09")
        self.assertEqual(display("00000000000000"), "00.000.000/0000-00")
        self.assertEqual(display("12ABC34501DE35"), "12.ABC.345/01DE-35")
        self.assertIsNone(display("12ABC34501DEAA"))
        self.assertIsNone(display("0000000000000"))
        self.assertIsNone(display("0000000000000a"))
        self.assertIsNone(display("34665388000161x"))

    def test_validate(self):
        self.assertIs(validate("34665388000161"), True)
        self.assertIs(validate("12ABC34501DE35"), True)
        self.assertIs(validate("Z46ABC88000164"), True)
        self.assertIs(validate("12ABC34501DEAA"), False)
        self.assertIs(validate("52599927000100"), False)
        self.assertIs(validate("00000000000"), False)
        self.assertIs(validate("34665388000161x"), False)

    def test_is_valid(self):
        # When CNPJ is not string, returns False
        self.assertIs(is_valid(1), False)

        # When CNPJ's len is different of 14, returns False
        self.assertIs(is_valid("1"), False)

        # When CNPJ does not contain only digits, returns False
        self.assertIs(is_valid("1112223334445-"), False)

        # When CNPJ has only the same digit, returns false
        for digit in "0123456789":
            self.assertIs(is_valid(digit * 14), False)
            self.assertIs(validate(digit * 14), False)
            self.assertIsNone(format_cnpj(digit * 14))

        # When rest_1 is lt 2 and the 13th digit is not 0, returns False
        self.assertIs(is_valid("1111111111315"), False)

        # When rest_1 is gte 2 and the 13th digit is not (11 - rest), returns
        # False
        self.assertIs(is_valid("1111111111115"), False)

        # When rest_2 is lt 2 and the 14th digit is not 0, returns False
        self.assertIs(is_valid("11111111121205"), False)

        # When rest_2 is gte 2 and the 14th digit is not (11 - rest), returns
        # False
        self.assertIs(is_valid("11111111113105"), False)

        # When CNPJ is valid
        self.assertIs(is_valid("34665388000161"), True)
        self.assertIs(is_valid("01838723000127"), True)

    def test_is_valid_with_version(self):
        for cnpj, version_1, version_2 in (
            ("03560714000142", True, True),
            (" 03.560.714/0001-42 ", True, True),
            ("12ABC34501DE35", False, True),
            ("12.abc.345/01de-35", False, True),
            ("12ABC34501DE34", False, False),
            ("11111111111111", False, False),
            ("0356071400014", False, False),
            ("", False, False),
            (None, False, False),
            (3560714000142, False, False),
        ):
            with self.subTest(cnpj=cnpj):
                self.assertIs(is_valid(cnpj, version=1), version_1)
                self.assertIs(is_valid(cnpj, version=2), version_2)

        self.assertIs(is_valid("12ABC34501DE35"), True)
        self.assertIs(is_valid("03.560.714/0001-42"), False)

    def test_generate(self):
        for _ in range(10_000):
            self.assertIs(validate(generate()), True)
            self.assertIsNotNone(display(generate()))
        self.assertIs(validate(generate(branch=1234)), True)

    def test_generate_with_branch(self):
        test_branches = [
            (1, "0001"),
            (2, "0002"),
            ("A", "000A"),
            ("ABCD", "ABCD"),
            (1234, "1234"),
            (12345, "1234"),
        ]
        for branch, final_branch in test_branches:
            generated_cnpj = generate(branch=branch)
            self.assertTrue(
                re.search(
                    rf"[0-9]{{8}}{final_branch}[0-9]{{2}}", generated_cnpj
                ),
                msg=(final_branch, generated_cnpj),
            )

    def test_generate_alphanumeric(self):
        for _ in range(10_000):
            generated = generate(alphanumeric=True)
            self.assertIs(validate(generated), True, msg=generated)
            self.assertIsNotNone(display(generated))
        self.assertIs(
            validate(generate(branch="1234", alphanumeric=True)), True
        )
        self.assertIs(
            validate(generate(branch="AB12", alphanumeric=True)), True
        )

    def test__hashdigit(self):
        self.assertEqual(_hashdigit("00000000000000", 13), 0)
        self.assertEqual(_hashdigit("00000000000000", 14), 0)
        self.assertEqual(_hashdigit("52513127000292", 13), 9)
        self.assertEqual(_hashdigit("52513127000292", 14), 9)

    def test__checksum(self):
        self.assertEqual(_checksum("00000000000000"), "00")
        self.assertEqual(_checksum("52513127000299"), "99")


@patch("brutils.cnpj.sieve")
class TestRemoveSymbols(TestCase):
    def test_remove_symbols(self, mock_sieve):
        # When call remove_symbols, it calls sieve
        remove_symbols("12.345.678/0001-90")
        mock_sieve.assert_called()


@patch("brutils.cnpj.is_valid")
class TestIsValidToFormat(TestCase):
    def test_when_cnpj_is_valid_returns_true_to_format(self, mock_is_valid):
        mock_is_valid.return_value = True

        # When cnpj is_valid, returns formatted cnpj
        self.assertEqual(format_cnpj("01838723000127"), "01.838.723/0001-27")

        # Checks if function is_valid_cnpj is called
        mock_is_valid.assert_called_once_with("01838723000127")

    def test_when_cnpj_is_not_valid_returns_none(self, mock_is_valid):
        mock_is_valid.return_value = False

        # When cnpj isn't valid, returns None
        self.assertIsNone(format_cnpj("01838723000127"))


class TestFormatCnpj(TestCase):
    def test_when_cnpj_is_alphanumeric_valid_returns_formatted_cnpj(self):
        self.assertEqual(format_cnpj("12ABC34501DE35"), "12.ABC.345/01DE-35")

    def test_when_cnpj_has_alphanumeric_check_digits_returns_none(self):
        self.assertIsNone(format_cnpj("12ABC34501DEAA"))


class TestFormatCNPJOptions(TestCase):
    def test_pad(self):
        self.assertIsNone(format_cnpj("191"))
        self.assertEqual(format_cnpj("191", pad=True), "00.000.000/0001-91")

    def test_refuses_digits_that_are_not_ascii(self):
        for digit in ("²", "٠", "１"):
            for value in (digit, f"{digit}0100", f"{digit}3560714000142"):
                self.assertIs(is_valid(value), False)
                self.assertIsNone(format_cnpj(value))
                self.assertIsNone(format_cnpj(value, pad=True))

    def test_obfuscate(self):
        self.assertEqual(
            format_cnpj("03560714000142", obfuscate=True), "**.560.714/0001-**"
        )


class TestGetCNPJInfo(TestCase):
    def test_invalid(self):
        for value in ("", "123", "abc", None, 123):
            self.assertIsNone(get_cnpj_info(value))

    def test_info_accepts_any_whitespace(self):
        for space in (" ", "\u00a0", "\u2003"):
            with self.subTest(space=space):
                self.assertIsNotNone(
                    get_cnpj_info(f"03.560.714{space}0001{space}42")
                )

        # In upper case, "ı" is "I"
        self.assertIsNone(get_cnpj_info("12Aı\u017f34501DE35", version=2))

    def test_alphanumeric_cnpj_needs_version_2(self):
        self.assertIsNone(get_cnpj_info("12ABC34501DE35"))
        self.assertEqual(
            get_cnpj_info("12ABC34501DE35", version=2)["root"], "12ABC345"
        )


if __name__ == "__main__":
    main()
