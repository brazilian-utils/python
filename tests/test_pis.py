from unittest import TestCase, main
from unittest.mock import patch

from brutils.pis import (
    _checksum,
    format_pis,
    generate,
    is_valid,
    remove_symbols,
)


class TestPIS(TestCase):
    def test_is_valid(self):
        # When PIS is not string, returns False
        self.assertIs(is_valid(1), False)
        self.assertIs(is_valid([]), False)
        self.assertIs(is_valid({}), False)
        self.assertIs(is_valid(None), False)

        # When PIS's len is different of 11, returns False
        self.assertIs(is_valid("123456789"), False)

        # When PIS does not contain only digits, returns False
        self.assertIs(is_valid("123pis"), False)
        self.assertIs(is_valid("123456789ab"), False)

        # When checksum digit doesn't match last digit, returns False
        self.assertIs(is_valid("11111111111"), False)
        self.assertIs(is_valid("11111111215"), False)
        self.assertIs(is_valid("12038619493"), False)

        # When PIS is valid
        self.assertIs(is_valid("12038619494"), True)
        self.assertIs(is_valid("12016784018"), True)
        self.assertIs(is_valid("12083210826"), True)

        # When PIS has symbols
        self.assertIs(is_valid("120.38619.49-4"), True)
        self.assertIs(is_valid(" (120) 38619/49*4 "), True)
        self.assertIs(is_valid("120.38619.49-4a"), False)

        # When PIS has only the same digit, returns False
        self.assertIs(is_valid("00000000000"), False)

    def test_checksum(self):
        # Checksum digit is 0 when the subtracted number is 10 or 11
        self.assertEqual(_checksum("1204152015"), 0)
        self.assertEqual(_checksum("1204433157"), 0)

        # Checksum digit is equal the subtracted number
        self.assertEqual(_checksum("1204917738"), 2)
        self.assertEqual(_checksum("1203861949"), 4)
        self.assertEqual(_checksum("1208321082"), 6)

    def test_generate(self):
        for _ in range(10_000):
            self.assertIs(is_valid(generate()), True)

    def test_generate_draws_again(self):
        with patch(
            "brutils.pis._random_digits",
            side_effect=["0000000000", "1203861949"],
        ):
            self.assertEqual(generate(), "12038619494")

    def test_remove_symbols(self):
        self.assertEqual(remove_symbols("00000000000"), "00000000000")
        self.assertEqual(remove_symbols("170.33259.50-4"), "17033259504")
        self.assertEqual(remove_symbols("134..2435/.-1892.-"), "1342435/1892")
        self.assertEqual(remove_symbols("abc1230916*!*&#"), "abc1230916*!*&#")
        self.assertEqual(remove_symbols("...---..."), "")

    def test_format(self):
        self.assertEqual(format_pis("14372195539"), "143.72195.53-9")
        self.assertEqual(format_pis("143.72195.53-9"), "143.72195.53-9")
        self.assertEqual(format_pis(14372195539), "143.72195.53-9")
        self.assertEqual(format_pis("1437"), "143.7")
        self.assertEqual(format_pis(""), "")
        self.assertEqual(format_pis(None, pad=True), "")


class TestFormatPISOptions(TestCase):
    def test_pad(self):
        self.assertEqual(format_pis("19", pad=True), "000.00000.01-9")

    def test_ignores_digits_that_are_not_ascii(self):
        for digit in ("²", "٠", "１"):
            for value in (digit, f"{digit}0100", f"{digit}5984775363"):
                self.assertIs(is_valid(value), False)
                self.assertIs(format_pis(value).isascii(), True)
                self.assertIs(format_pis(value, pad=True).isascii(), True)

    def test_obfuscate(self):
        self.assertEqual(
            format_pis("55984775363", obfuscate=True), "***.84775.36-*"
        )


if __name__ == "__main__":
    main()
