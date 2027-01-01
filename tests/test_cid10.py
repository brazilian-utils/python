from unittest import TestCase, main

from brutils import get_cid10, is_valid_cid10
from brutils._internals import _load_data


class TestCid10(TestCase):
    def test_every_code(self):
        table = _load_data("cid10")

        self.assertEqual(len(table), 14237)

        for code, description in table.items():
            with self.subTest(code=code):
                info = get_cid10(code)

                self.assertRegex(code, r"^[A-Z][0-9]{2,3}$")
                self.assertIs(is_valid_cid10(code), True)
                self.assertTrue(description.strip())
                self.assertEqual(info["description"], description)


if __name__ == "__main__":
    main()
