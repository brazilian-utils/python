from unittest import TestCase, main
from unittest.mock import patch

from scripts import isbn


def rule(value, size):
    return f"<Rule><Range>{value}</Range><Length>{size}</Length></Rule>"


def message(rules):
    return (
        "<ISBNRangeMessage><EAN.UCC><Prefix>978</Prefix><Agency>ISBN</Agency>"
        f"<Rules>{rule('0000000-5999999', 1)}</Rules></EAN.UCC>"
        "<Group><Prefix>978-65</Prefix><Agency>Brasil &amp; x</Agency>"
        f"<Rules>{rules}</Rules></Group></ISBNRangeMessage>"
    ).encode()


class TestIsbn(TestCase):
    def test_build(self):
        content = message(
            rule("0000000-0199999", 2)
            + rule("0200000-2499999", 0)
            + rule("5000000-9999999", 6)
        )

        with (
            patch.object(isbn, "fetch", return_value=content),
            patch.object(isbn, "check_size") as check_size,
        ):
            ranges = isbn.build()["isbn_ranges"]

        self.assertEqual(check_size.call_count, 2)
        # What the source leaves out has the size 0
        self.assertEqual(ranges["prefixes"], {"978": "51,0"})
        self.assertEqual(
            ranges["groups"],
            {"978-65": ["Brasil & x", "012,240,40,6"]},
        )

    def test_unexpected_ranges(self):
        for rules in (
            rule("0-9", 1),
            rule("0000000-9999999", "x"),
            rule("0000000-4999999", 1) + rule("4000000-9999999", 1),
        ):
            with self.assertRaises(ValueError):
                isbn.parse_isbn_ranges(message(rules))


if __name__ == "__main__":
    main()
