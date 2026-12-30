from decimal import Decimal
from unittest import TestCase, main

from brutils import (
    convert_number_to_words,
)


class TestNumber(TestCase):
    def test_types(self):
        self.assertEqual(convert_number_to_words(Decimal("-2.9")), "menos dois")

        for value in (
            "1",
            None,
            True,
            float("nan"),
            float("inf"),
            Decimal("sNaN"),
            10**15,
            10**400,
        ):
            self.assertEqual(convert_number_to_words(value), "")


if __name__ == "__main__":
    main()
