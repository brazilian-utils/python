from unittest import TestCase, main

from brutils import is_valid_ncm
from brutils._internals import _load_data


class TestNcm(TestCase):
    def test_every_code(self):
        codes = _load_data("ncm")

        self.assertEqual(len(codes), 10516)

        for code in codes:
            with self.subTest(code=code):
                self.assertRegex(code, r"^[0-9]{8}$")
                self.assertIs(is_valid_ncm(code), True)


if __name__ == "__main__":
    main()
