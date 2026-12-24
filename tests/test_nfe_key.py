from unittest import TestCase, main

from brutils import (
    get_nfe_key_info,
    is_valid_nfe_key,
    parse_nfe_key,
)

KEY = "35170458716523000119550010000000121000123458"


class TestNfeKey(TestCase):
    def test_any_changed_digit_is_invalid(self):
        self.assertIs(is_valid_nfe_key(KEY), True)

        for position, digit in enumerate(KEY):
            other = str((int(digit) + 1) % 10)
            changed = KEY[:position] + other + KEY[position + 1 :]
            self.assertIs(is_valid_nfe_key(changed), False)

    def test_not_a_key(self):
        for value in (
            KEY[:-1],
            int(KEY),
            None,
            "35503082258716523000119000000000001226011357924683",
        ):
            self.assertIs(is_valid_nfe_key(value), False)
            self.assertIsNone(get_nfe_key_info(value))

    def test_prefix_letters_inside_the_cnpj(self):
        # Only a prefix at the start is removed
        key = "35170412CTE345000137550010000000121000123452"

        for value in (key, f"NFe{key}", f" CTe{key} "):
            self.assertEqual(parse_nfe_key(value), key)
            self.assertIs(is_valid_nfe_key(value), True)


if __name__ == "__main__":
    main()
