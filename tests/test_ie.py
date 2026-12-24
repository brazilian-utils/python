from unittest import TestCase, main

from brutils import (
    is_valid_ie,
)
from brutils.data.enums import UF
from brutils.ie import VALIDATORS


class TestIe(TestCase):
    def test_every_state_has_an_algorithm(self):
        self.assertEqual(set(VALIDATORS), set(UF.names))

    def test_state_is_case_insensitive(self):
        self.assertIs(is_valid_ie("01.349.541/474-57", " ac "), True)

    def test_invalid(self):
        self.assertIs(is_valid_ie("01.349.541/474-57", "XX"), False)
        self.assertIs(is_valid_ie(None, "SP"), False)
        self.assertIs(is_valid_ie(), False)

        for uf in UF.names:
            with self.subTest(uf=uf):
                self.assertIs(is_valid_ie("", uf), False)
                self.assertIs(is_valid_ie("1" * 20, uf), False)


if __name__ == "__main__":
    main()
