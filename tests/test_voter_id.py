from unittest import TestCase, main

from brutils import get_voter_id_info
from brutils.voter_id import (
    _calculate_vd1,
    _calculate_vd2,
    _get_federative_union,
    _get_sequential_number,
    _get_verifying_digits,
    format_voter_id,
    generate,
    is_valid,
)


class TestIsValid(TestCase):
    def test_valid_voter_id(self):
        # test a valid voter id number
        voter_id = "217633460930"
        self.assertIs(is_valid(voter_id), True)
        self.assertIsInstance(is_valid(voter_id), bool)

    def test_invalid_voter_id(self):
        # test an invalid voter id number (dv1 & UF fail)
        voter_id = "123456789011"
        self.assertIs(is_valid(voter_id), False)

    def test_invalid_length(self):
        # Test an invalid length for voter id
        invalid_length_short = "12345678901"
        invalid_length_long = "1234567890123"
        self.assertIs(is_valid(invalid_length_short), False)
        self.assertIs(is_valid(invalid_length_long), False)

    def test_invalid_characters(self):
        # Test voter id with non-numeric characters
        invalid_characters = "ABCD56789012"
        invalid_group = "217633 460 930"
        self.assertIs(is_valid(invalid_characters), False)
        self.assertIs(is_valid(invalid_group), False)
        self.assertIs(is_valid(None), False)
        self.assertIs(is_valid(217633460930), False)

    def test_symbols(self):
        self.assertIs(is_valid("2176 3346 09 30"), True)
        self.assertIs(is_valid(" 2176.3346-09/30 "), True)

    def test_without_the_zeros_on_the_left(self):
        self.assertIs(is_valid("000012340639"), True)
        self.assertIs(is_valid("12340639"), True)
        self.assertIs(is_valid("1234 06 39"), True)

    def test_13_digits(self):
        self.assertIs(is_valid("3244567800167"), False)

    def test_invalid_vd1(self):
        voter_id = "427503840223"
        self.assertIs(is_valid(voter_id), False)

    def test_invalid_vd2(self):
        voter_id = "427503840214"
        self.assertIs(is_valid(voter_id), False)

    def test_get_voter_id_parts(self):
        voter_id = "12345678AB12"

        sequential_number = _get_sequential_number(voter_id)
        federative_union = _get_federative_union(voter_id)
        verifying_digits = _get_verifying_digits(voter_id)

        self.assertEqual(sequential_number, "12345678")
        self.assertIsInstance(sequential_number, str)

        self.assertEqual(federative_union, "AB")
        self.assertIsInstance(federative_union, str)

        self.assertEqual(verifying_digits, "12")
        self.assertIsInstance(verifying_digits, str)

    def test_calculate_vd1(self):
        self.assertIs(_calculate_vd1("07881476", "03"), 6)

        # test edge case: when federative union is SP and rest is 0, declare vd1 as 1
        self.assertIs(_calculate_vd1("73146499", "01"), 1)
        # test edge case: when federative union is MG and rest is 0, declare vd1 as 1
        self.assertIs(_calculate_vd1("42750359", "02"), 1)
        # test edge case: rest is 10, declare vd1 as 0
        self.assertIs(_calculate_vd1("73146415", "03"), 0)
        self.assertIsInstance(_calculate_vd1("73146415", "03"), int)

    def test_calculate_vd2(self):
        self.assertIs(_calculate_vd2("02", 7), 2)
        # edge case: if rest == 10, declare vd2 as zero
        self.assertIs(_calculate_vd2("03", 7), 0)
        # edge case: if UF is "01" (for SP) and rest == 0
        # declare dv2 as 1 instead
        self.assertIs(_calculate_vd2("01", 4), 1)
        # edge case: if UF is "02" (for MG) and rest == 0
        # declare dv2 as 1 instead
        self.assertIs(_calculate_vd2("02", 8), 1)
        self.assertIsInstance(_calculate_vd2("02", 8), int)

    def test_generate_voter_id(self):
        # test if is_valid a voter id from MG
        voter_id = generate(federative_union="MG")
        self.assertIs(is_valid(voter_id), True)

        # test if is_valid a voter id from AC
        voter_id = generate(federative_union="AC")
        self.assertIs(is_valid(voter_id), True)

        # test if is_valid a voter id from foreigner
        voter_id = generate()
        self.assertIs(is_valid(voter_id), True)
        self.assertIsInstance(voter_id, str)

        # an unknown UF is the same as "ZZ"
        for uf in ("XX", "", None, "zz"):
            self.assertEqual(generate(federative_union=uf)[8:10], "28")

        self.assertEqual(generate(federative_union=" mg ")[8:10], "02")

    def test_format_voter_id(self):
        self.assertEqual(format_voter_id("277627122852"), "2776 2712 28 52")
        self.assertIsInstance(format_voter_id("277627122852"), str)
        self.assertEqual(format_voter_id("2776 2712 28 52"), "2776 2712 28 52")
        self.assertEqual(format_voter_id(277627122852), "2776 2712 28 52")
        self.assertEqual(format_voter_id("2776271"), "2776 271")
        self.assertEqual(format_voter_id("abc"), "")
        self.assertEqual(format_voter_id(None, pad=True), "")


class TestFormatVoterIdOptions(TestCase):
    def test_pad(self):
        self.assertEqual(format_voter_id("12340639"), "1234 0639")
        self.assertEqual(
            format_voter_id("12340639", pad=True), "0000 1234 06 39"
        )

    def test_ignores_digits_that_are_not_ascii(self):
        for digit in ("²", "٠", "１"):
            for value in (digit, f"{digit}0100", f"{digit}90847092828"):
                self.assertIs(is_valid(value), False)
                self.assertIs(format_voter_id(value).isascii(), True)
                self.assertIs(format_voter_id(value, pad=True).isascii(), True)

    def test_obfuscate(self):
        self.assertEqual(
            format_voter_id("690847092828", obfuscate=True), "***8 4709 28 **"
        )


class TestGetVoterIdInfo(TestCase):
    def test_invalid(self):
        for value in ("", "123", "abc", None, 123):
            self.assertIsNone(get_voter_id_info(value))


if __name__ == "__main__":
    main()
