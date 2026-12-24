from unittest import TestCase, main

from brutils import get_cest, is_valid_cest
from brutils._internals import _load_data


class TestCest(TestCase):
    def test_every_code(self):
        table = _load_data("cest")

        self.assertEqual(len(table), 1040)

        for code, description in table.items():
            with self.subTest(code=code):
                info = get_cest(code)

                self.assertRegex(code, r"^[0-9]{7}$")
                self.assertIs(is_valid_cest(code), True)
                self.assertTrue(description.strip())
                self.assertEqual(info["description"], description)
                self.assertTrue(info["segment"])


if __name__ == "__main__":
    main()
