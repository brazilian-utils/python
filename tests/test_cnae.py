from unittest import TestCase, main

from brutils import get_cnae, is_valid_cnae
from brutils._internals import _load_data


class TestCnae(TestCase):
    def test_every_code(self):
        table = _load_data("cnae")

        self.assertEqual(len(table), 1332)

        for code, description in table.items():
            with self.subTest(code=code):
                info = get_cnae(code)

                self.assertRegex(code, r"^[0-9]{7}$")
                self.assertIs(is_valid_cnae(code), True)
                self.assertTrue(description.strip())
                self.assertEqual(info["description"], description)


if __name__ == "__main__":
    main()
