from unittest import TestCase, main

from brutils import (
    is_valid_cst,
)


class TestCst(TestCase):
    def test_with_tax_that_is_not_a_string(self):
        self.assertIs(is_valid_cst("00", ["icms"]), True)

    def test_with_invalid_tax(self):
        self.assertIs(is_valid_cst("00", "iss"), is_valid_cst("00"))


if __name__ == "__main__":
    main()
