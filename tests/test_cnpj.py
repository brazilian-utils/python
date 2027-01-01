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

    def test_generate(self):
        for _ in range(10_000):
            cnpj = generate()
            self.assertIs(is_valid(cnpj), True, msg=cnpj)
            self.assertNotEqual(cnpj[8:12], "0000")

    def test_generate_with_branch(self):
        for version in (1, 2):
            for branch, expected in ((1, "0001"), (1234, "1234")):
                with self.subTest(version=version, branch=branch):
                    cnpj = generate(version, branch)
                    self.assertEqual(cnpj[8:12], expected)
                    self.assertIs(is_valid(cnpj, version), True)

    def test_generate_with_invalid_branch(self):
        for branch in (0, -1, 10000, 1.5, True, "12", None):
            with (
                self.subTest(branch=branch),
                patch(
                    "brutils.cnpj.random.choices",
                    side_effect=[list("12345678"), list("4321")],
                ),
            ):
                self.assertEqual(generate(branch=branch)[8:12], "4321")

    def test_generate_draws_again(self):
        with patch(
            "brutils.cnpj.random.choices",
            side_effect=[
                list("12345678"),
                list("0000"),
                list("11111111"),
                list("1111"),
                list("03560714"),
                list("0001"),
            ],
        ):
            self.assertEqual(generate(), "03560714000142")

    def test_generate_alphanumeric(self):
        has_letter = False

        for _ in range(1000):
            cnpj = generate(version=2)
            has_letter |= not cnpj.isdigit()
            self.assertIs(is_valid(cnpj, version=2), True, msg=cnpj)

        self.assertIs(has_letter, True)

    def test_is_valid_symbols(self):
        for cnpj in ("03.560.714/0001-42", " 03 560 714 0001 42 "):
            with self.subTest(cnpj=cnpj):
                self.assertIs(is_valid(cnpj), True)

        for cnpj in ("0356.0714/0001-42", "03.560.714/0001-42x", ""):
            with self.subTest(cnpj=cnpj):
                self.assertIs(is_valid(cnpj), False)

    def test_is_valid_version(self):
        for cnpj in ("12ABC34501DE35", "12.abc.345/01de-35"):
            with self.subTest(cnpj=cnpj):
                self.assertIs(is_valid(cnpj), False)
                self.assertIs(is_valid(cnpj, version=2), True)

        self.assertIs(is_valid("03560714000142", version=2), True)
        self.assertIs(is_valid("1" * 14, version=2), False)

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


class TestFormatCNPJ(TestCase):
    def test_format_cnpj(self):
        self.assertEqual(format_cnpj("03560714000142"), "03.560.714/0001-42")
        self.assertEqual(
            format_cnpj("03.560.714/0001-42"), "03.560.714/0001-42"
        )
        self.assertEqual(format_cnpj(34665388000161), "34.665.388/0001-61")

    def test_incomplete(self):
        self.assertEqual(format_cnpj("191"), "19.1")
        self.assertEqual(format_cnpj("035607140001"), "03.560.714/0001")

    def test_nothing_to_format(self):
        for value in ("", "abc", None, -1):
            with self.subTest(value=value):
                self.assertEqual(format_cnpj(value, pad=True), "")

    def test_version(self):
        self.assertEqual(
            format_cnpj("12abc34501de35", version=2), "12.ABC.345/01DE-35"
        )
        self.assertEqual(format_cnpj("12ABC34501DE35"), "12.345.013/5")

    def test_pad(self):
        self.assertEqual(format_cnpj("191", pad=True), "00.000.000/0001-91")

    def test_ignores_digits_that_are_not_ascii(self):
        for digit in ("²", "٠", "１"):
            for value in (digit, f"{digit}0100", f"{digit}3560714000142"):
                self.assertIs(is_valid(value), False)
                self.assertIs(format_cnpj(value).isascii(), True)
                self.assertIs(format_cnpj(value, pad=True).isascii(), True)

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
