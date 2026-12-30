from unittest import TestCase, main

from brutils import (
    get_pix_key_info,
    is_valid_pix_key,
)


class TestPixKey(TestCase):
    def test_accept(self):
        self.assertIs(is_valid_pix_key("a@b.com", ["email"]), True)
        self.assertIs(is_valid_pix_key("a@b.com", ["cpf", "cnpj"]), False)
        self.assertIs(is_valid_pix_key("a@b.com", []), False)

    def test_cnpj_with_any_whitespace(self):
        for space in (" ", "\u00a0", "\u2003"):
            with self.subTest(space=space):
                self.assertEqual(
                    get_pix_key_info(f"03.560.714{space}0001{space}42"),
                    {"type": "cnpj", "value": "03560714000142"},
                )

    def test_cpf_comes_before_phone(self):
        # The same 11 digits are a valid CPF and a valid mobile phone.
        self.assertEqual(get_pix_key_info("11987654321")["type"], "phone")
        self.assertEqual(get_pix_key_info("12345678909")["type"], "cpf")


if __name__ == "__main__":
    main()
