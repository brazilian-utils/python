from unittest import TestCase, main

from brutils import get_cfop, is_valid_cfop
from brutils._internals import _load_data


class TestCfop(TestCase):
    def test_every_code(self):
        table = _load_data("cfop")

        self.assertEqual(len(table), 619)

        for code, description in table.items():
            with self.subTest(code=code):
                info = get_cfop(code)

                self.assertRegex(code, r"^[0-9]{4}$")
                self.assertIs(is_valid_cfop(code), True)
                self.assertTrue(description.strip())
                self.assertEqual(info["description"], description)


if __name__ == "__main__":
    main()
