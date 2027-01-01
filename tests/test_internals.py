from decimal import Decimal
from unittest import TestCase, main

from brutils._internals import (
    NOT_GIVEN,
    _apply_mask,
    _is_ascii_digits,
    _is_code,
    _is_finite,
    _is_repeated,
    _load_data,
    _mod10,
    _mod11_remainder,
    _only_alphanumeric,
    _only_digits,
    _pad_code,
    _random_digits,
)


class TestInternals(TestCase):
    def test_is_code(self):
        for value in ("", "abc", 0, 123, 2**53 - 1):
            self.assertIs(_is_code(value), True)

        for value in (None, True, -1, 1.0, 2**53, [], {}):
            self.assertIs(_is_code(value), False)

    def test_is_finite(self):
        for value in (0, -1.5, 10**300, Decimal("0.1")):
            self.assertIs(_is_finite(value), True)

        for value in (
            float("inf"),
            float("nan"),
            10**400,
            Decimal("1e400"),
            Decimal("sNaN"),
        ):
            self.assertIs(_is_finite(value), False)

    def test_not_given(self):
        self.assertEqual(repr(NOT_GIVEN), "NOT_GIVEN")

    def test_only_digits(self):
        self.assertEqual(_only_digits("1.2-3/a4"), "1234")
        self.assertEqual(_only_digits(1234), "1234")
        self.assertEqual(_only_digits("١٢٣"), "")
        self.assertEqual(_only_digits(None), "")

    def test_only_alphanumeric(self):
        self.assertEqual(_only_alphanumeric("ab-1.ç"), "AB1")
        self.assertEqual(_only_alphanumeric(None), "")

    def test_apply_mask(self):
        self.assertEqual(_apply_mask("1234", "00.00"), "12.34")
        self.assertEqual(_apply_mask("12", "00.00"), "12")
        self.assertEqual(_apply_mask("123456", "00.00"), "12.34")
        self.assertEqual(_apply_mask("1", "00.00", pad=True), "00.01")
        self.assertEqual(_apply_mask("", "00.00", pad=True), "")
        self.assertEqual(_apply_mask("1234", "**.00"), "**.34")

    def test_pad_code(self):
        self.assertEqual(_pad_code(1, 3), "001")
        self.assertEqual(_pad_code(" 01 ", 3), "001")
        self.assertEqual(_pad_code("1.0", 4), "1.0")

    def test_is_ascii_digits(self):
        self.assertIs(_is_ascii_digits("0123456789"), True)

        for value in ("", "12a", "1 2", "²", "٠", "１", None, 12):
            self.assertIs(_is_ascii_digits(value), False)

    def test_is_repeated(self):
        self.assertIs(_is_repeated("111"), True)
        self.assertIs(_is_repeated("112"), False)
        self.assertIs(_is_repeated(""), False)

    def test_checksums(self):
        self.assertEqual(_mod10("411111111111111"), 1)
        self.assertEqual(_mod11_remainder("12"), (2 * 2 + 1 * 3) % 11)
        self.assertEqual(_mod11_remainder("111", max_weight=3), 7)

    def test_random_digits(self):
        self.assertRegex(_random_digits(9), r"^[0-9]{9}$")

    def test_load_data(self):
        # The file is read only once.
        self.assertIs(
            _load_data("legal_process_ids"), _load_data("legal_process_ids")
        )


if __name__ == "__main__":
    main()
