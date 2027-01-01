from unittest import TestCase, main
from unittest.mock import patch

from brutils import is_valid_license_plate, parse_license_plate
from brutils.license_plate import (
    _is_valid_mercosul,
    _is_valid_old_format,
    convert_to_mercosul,
    format_license_plate,
    generate,
    get_format,
    remove_symbols,
)


class TestLicensePlate(TestCase):
    def test_remove_symbols(self):
        self.assertEqual(remove_symbols("ABC-123"), "ABC123")
        self.assertEqual(remove_symbols("abc123"), "abc123")
        self.assertEqual(remove_symbols("ABCD123"), "ABCD123")
        self.assertEqual(remove_symbols("A-B-C-1-2-3"), "ABC123")
        self.assertEqual(remove_symbols("@abc#-#123@"), "@abc##123@")
        self.assertEqual(remove_symbols("@---#"), "@#")
        self.assertEqual(remove_symbols("---"), "")

    def test_convert_license_plate_to_mercosul(self):
        # when license plate is not an instance of string, returns ""
        self.assertEqual(convert_to_mercosul(1234567), "")

        # when license plate has a length different from 7, returns ""
        self.assertEqual(convert_to_mercosul("ABC123"), "")
        self.assertEqual(convert_to_mercosul("ABC12356"), "")

        # when then license plate's 5th character is not a number, return ""
        self.assertEqual(convert_to_mercosul("ABC1A34"), "")
        self.assertEqual(convert_to_mercosul("ABC1-34"), "")
        self.assertEqual(convert_to_mercosul("ABC1*34"), "")
        self.assertEqual(convert_to_mercosul("ABC1_34"), "")
        self.assertEqual(convert_to_mercosul("ABC1%34"), "")
        self.assertEqual(convert_to_mercosul("ABC1 34"), "")

        # when then license plate's 5th character is 0, return with a letter A
        self.assertEqual(convert_to_mercosul("AAA1011"), "AAA1A11")
        # when then license plate's 5th character is 1, return with a letter B
        self.assertEqual(convert_to_mercosul("AAA1111"), "AAA1B11")
        # when then license plate's 5th character is 2, return with a letter C
        self.assertEqual(convert_to_mercosul("AAA1211"), "AAA1C11")
        # when then license plate's 5th character is 3, return with a letter D
        self.assertEqual(convert_to_mercosul("AAA1311"), "AAA1D11")
        # when then license plate's 5th character is 4, return with a letter E
        self.assertEqual(convert_to_mercosul("AAA1411"), "AAA1E11")
        # when then license plate's 5th character is 5, return with a letter F
        self.assertEqual(convert_to_mercosul("AAA1511"), "AAA1F11")
        # when then license plate's 5th character is 6, return with a letter G
        self.assertEqual(convert_to_mercosul("AAA1611"), "AAA1G11")
        # when then license plate's 5th character is 7, return with a letter H
        self.assertEqual(convert_to_mercosul("AAA1711"), "AAA1H11")
        # when then license plate's 5th character is 8, return with a letter I
        self.assertEqual(convert_to_mercosul("AAA1811"), "AAA1I11")
        # when then license plate's 5th character is 9, return with a letter J
        self.assertEqual(convert_to_mercosul("AAA1911"), "AAA1J11")

        # when then license is provided in lowercase, it's correctly converted
        # and then returned value is in uppercase
        self.assertEqual(convert_to_mercosul("abc1234"), "ABC1C34")

        # separators are ignored
        self.assertEqual(convert_to_mercosul("ABC-1234"), "ABC1C34")

    def test_format_license_plate(self):
        self.assertEqual(format_license_plate("ABC1234"), "ABC-1234")
        self.assertEqual(format_license_plate("abc1234"), "ABC-1234")
        self.assertEqual(format_license_plate("ABC1D23"), "ABC1D23")
        self.assertEqual(format_license_plate("abc1d23"), "ABC1D23")
        self.assertEqual(format_license_plate("ABC-1D23"), "ABC1D23")

        # Incomplete values
        self.assertEqual(format_license_plate("ab"), "AB")
        self.assertEqual(format_license_plate("abc"), "ABC")
        self.assertEqual(format_license_plate("abc1"), "ABC-1")
        self.assertEqual(format_license_plate("abc1d"), "ABC1D")

        for value in ("ABCD123", "1234", "AB1", "ABC1DE", "", None):
            with self.subTest(value=value):
                self.assertEqual(format_license_plate(value), "")

    def test_get_format(self):
        # Old format
        self.assertEqual(get_format("ABC1234"), "LLLNNNN")
        self.assertEqual(get_format("abc1234"), "LLLNNNN")

        # Mercosul
        self.assertEqual(get_format("ABC4E67"), "LLLNLNN")
        self.assertEqual(get_format("XXX9X99"), "LLLNLNN")
        self.assertEqual(get_format("ABC-1D23"), "LLLNLNN")

        # Invalid
        self.assertIsNone(get_format(None))
        self.assertIsNone(get_format(""))
        self.assertIsNone(get_format("invalid plate"))

    def test_generate_license_plate(self):
        with patch(
            "brutils.license_plate.choice", side_effect=lambda items: items[-1]
        ):
            self.assertEqual(generate(format="LLLNNNN"), "ZZZ9999")
            self.assertEqual(generate(format="LLLNLNN"), "ZZZ9Z99")

        for _ in range(10_000):
            self.assertTrue(_is_valid_mercosul(generate(format="LLLNLNN")))

        for _ in range(10_000):
            self.assertTrue(_is_valid_old_format(generate(format="LLLNNNN")))

        # When no format is provided, returns a valid Mercosul license plate
        self.assertTrue(_is_valid_mercosul(generate()))

        # Any other format is the Mercosul one
        for format in ("LNLNLNL", "lllnnnn", "", None):
            self.assertTrue(_is_valid_mercosul(generate(format)))


class TestParseLicensePlate(TestCase):
    def test_parse_license_plate(self):
        self.assertEqual(parse_license_plate(" abc-1d23 "), "ABC1D23")
        self.assertEqual(parse_license_plate(1234), "")


class TestLicensePlateFormats(TestCase):
    def test_new_mercosul_letters(self):
        letters = {generate()[4] for _ in range(1000)}
        self.assertEqual(letters, set("KLMNOPQRSTUVWXYZ"))

    def test_format_names_in_is_valid(self):
        self.assertIs(is_valid_license_plate("ABC1234", "LLLNNNN"), True)
        self.assertIs(is_valid_license_plate("ABC1D34", "LLLNNNN"), False)
        self.assertIs(is_valid_license_plate("ABC1D34", "LLLNLNN"), True)
        self.assertIs(is_valid_license_plate("ABC1234", "LLLNLNN"), False)


if __name__ == "__main__":
    main()
