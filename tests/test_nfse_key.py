from unittest import TestCase, main

from brutils import (
    get_nfse_key_info,
    is_valid_nfse_key,
)

KEY = "35503082258716523000119000000000001226011357924683"


class TestNfseKey(TestCase):
    def test_any_changed_digit_is_invalid(self):
        self.assertIs(is_valid_nfse_key(KEY), True)

        for position, digit in enumerate(KEY):
            other = str((int(digit) + 1) % 10)
            changed = KEY[:position] + other + KEY[position + 1 :]
            self.assertIs(is_valid_nfse_key(changed), False)

    def test_any_whitespace(self):
        for space in (" ", "\u00a0", "\u2003"):
            with self.subTest(space=space):
                self.assertIs(
                    is_valid_nfse_key(f"nfs{KEY[:7]}{space}{KEY[7:]}"), True
                )

    def test_not_a_key(self):
        for value in (
            KEY[:-1],
            int(KEY),
            None,
            "35170458716523000119550010000000121000123458",
        ):
            self.assertIs(is_valid_nfse_key(value), False)
            self.assertIsNone(get_nfse_key_info(value))


if __name__ == "__main__":
    main()
