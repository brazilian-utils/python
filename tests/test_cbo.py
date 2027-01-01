from unittest import TestCase, main

from brutils import get_cbo, is_valid_cbo
from brutils._internals import _load_data


class TestCbo(TestCase):
    def test_every_code(self):
        table = _load_data("cbo")

        self.assertEqual(len(table), 2725)

        for code, description in table.items():
            with self.subTest(code=code):
                info = get_cbo(code)

                self.assertRegex(code, r"^[0-9]{6}$")
                self.assertIs(is_valid_cbo(code), True)
                self.assertTrue(description.strip())
                self.assertEqual(info["description"], description)


if __name__ == "__main__":
    main()
