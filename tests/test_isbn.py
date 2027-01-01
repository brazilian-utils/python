from unittest import TestCase, main

from brutils import (
    format_isbn,
    get_isbn_info,
    is_valid_gtin,
    is_valid_isbn,
    parse_isbn,
)


class TestIsbn(TestCase):
    def test_info_of_a_range_not_assigned(self):
        # Valid check digit, but the group 979-20 is not in use
        self.assertIs(is_valid_isbn("9792000000005"), True)
        self.assertIsNone(get_isbn_info("9792000000005"))

    def test_elements(self):
        for isbn in ("9788533302273", "9786589999010", "9789295055124"):
            info = get_isbn_info(isbn)
            elements = (
                info["prefix"],
                info["registration_group"],
                info["registrant"],
                info["publication"],
                str(info["check_digit"]),
            )
            self.assertEqual("".join(elements), isbn)
            self.assertEqual(format_isbn(isbn), "-".join(elements))
            self.assertEqual(parse_isbn(format_isbn(isbn)), isbn)

    def test_printed_music_is_not_isbn(self):
        self.assertIs(is_valid_gtin("9790260000438"), True)
        self.assertIs(is_valid_isbn("9790260000438"), False)


if __name__ == "__main__":
    main()
