from unittest import TestCase, main

from brutils.passport import format_passport, generate, is_valid, remove_symbols


class TestCPF(TestCase):
    def test_is_valid(self):
        # When passport is not string, returns False
        self.assertIs(is_valid(1), False)  # type: ignore

        # When passport's len is different of 8, returns False
        self.assertIs(is_valid("1"), False)

        # When passport does not contain only digits, returns False
        self.assertIs(is_valid("1112223334-"), False)

        # When cpf is valid
        self.assertIs(is_valid("AA111111"), True)
        self.assertIs(is_valid("CL125167"), True)

        # Case and symbols are ignored
        self.assertIs(is_valid("cl-125.167"), True)
        self.assertIs(is_valid("CL1251678"), False)

    def test_generate(self):
        for _ in range(10_000):
            self.assertIs(is_valid(generate()), True)

    def test_remove_symbols(self):
        # When there are no symbols, returns the same string
        self.assertEqual(remove_symbols("Ab123456"), "Ab123456")

        # When there are spaces, returns the string without them
        self.assertEqual(remove_symbols(" AB 123 456 "), "AB123456")

        # When there are dashes, returns the string without them
        self.assertEqual(remove_symbols("-AB1-23-4-56-"), "AB123456")

        # When there are dots, returns the string without them
        self.assertEqual(remove_symbols(".AB.1.23.456."), "AB123456")

        # When there are multiple symbols, returns the string without any of them
        self.assertEqual(remove_symbols(".A B.1.2-3.45 -. 6."), "AB123456")


class TestFormatPassport(TestCase):
    def test_format_passport(self):
        self.assertEqual(format_passport("yz 987654"), "YZ987654")
        self.assertEqual(format_passport("AB-123.4567"), "AB123456")
        self.assertEqual(format_passport("acd12736"), "ACD12736")
        self.assertEqual(format_passport("ab12"), "AB12")
        self.assertEqual(format_passport(""), "")
        self.assertEqual(format_passport(None), "")


if __name__ == "__main__":
    main()
