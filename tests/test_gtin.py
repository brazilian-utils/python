from unittest import TestCase, main

from brutils import (
    is_valid_gtin,
)


class TestGtin(TestCase):
    def test_too_long_for_an_integer(self):
        # Python refuses to convert so many digits to an integer
        self.assertIs(is_valid_gtin("1" * 5000), False)

    def test_lengths(self):
        self.assertIs(is_valid_gtin("7890000000017", [13, 14]), True)
        self.assertIs(is_valid_gtin("7890000000017", [8]), False)
        self.assertIs(is_valid_gtin("7890000000017", []), False)


if __name__ == "__main__":
    main()
