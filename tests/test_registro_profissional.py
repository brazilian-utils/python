from unittest import TestCase, main

from brutils import (
    is_valid_registro_profissional,
)


class TestRegistroProfissional(TestCase):
    def test_no_arguments(self):
        self.assertIs(is_valid_registro_profissional(), False)

    def test_unknown_council(self):
        self.assertIs(is_valid_registro_profissional("123456/SP", "ABC"), False)

    def test_uf(self):
        self.assertIs(
            is_valid_registro_profissional("123456/SP", "CRM", "sp"), True
        )
        self.assertIs(
            is_valid_registro_profissional("123456/SP", "CRM", "RJ"), False
        )


if __name__ == "__main__":
    main()
