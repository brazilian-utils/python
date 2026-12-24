from unittest import TestCase, main

from brutils import (
    is_valid_bank_account,
)


class TestBankAccount(TestCase):
    def test_no_arguments(self):
        self.assertIs(is_valid_bank_account(), False)

    def test_wrong_check_digit(self):
        self.assertIs(
            is_valid_bank_account("001", "1584", "00210169", "6"), True
        )
        self.assertIs(
            is_valid_bank_account("001", "1584", "00210169", "7"), False
        )

    def test_not_strings(self):
        self.assertIs(is_valid_bank_account(1, 1584, 210169, 6), False)


if __name__ == "__main__":
    main()
