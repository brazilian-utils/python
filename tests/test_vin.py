from unittest import TestCase, main

from brutils import (
    is_valid_vin,
)


class TestVin(TestCase):
    def test_check_digit_is_optional(self):
        self.assertIs(is_valid_vin("1HGCM82643A004352"), True)
        self.assertIs(is_valid_vin("1HGCM82643A004352", True), False)
        self.assertIs(is_valid_vin("1HGCM82633A004352", True), True)

    def test_forbidden_letters(self):
        for letter in "IOQioq":
            self.assertIs(is_valid_vin(f"1HGCM82633A00435{letter}"), False)


if __name__ == "__main__":
    main()
