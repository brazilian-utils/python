from unittest import TestCase, main

from brutils import get_service_item, is_valid_service_item
from brutils._internals import _load_data


class TestServiceItem(TestCase):
    def test_every_code(self):
        table = _load_data("service_item")

        self.assertEqual(len(table), 200)

        for code, description in table.items():
            with self.subTest(code=code):
                info = get_service_item(code)

                self.assertRegex(code, r"^[0-9]{4}$")
                self.assertIs(is_valid_service_item(code), True)
                self.assertTrue(description.strip())
                self.assertEqual(info["description"], description)


if __name__ == "__main__":
    main()
