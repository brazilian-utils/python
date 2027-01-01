from unittest import TestCase
from unittest.mock import patch

from brutils import generate_renavam
from brutils.renavam import is_valid_renavam


class TestRENAVAM(TestCase):
    def test_is_valid_renavam(self):
        self.assertTrue(is_valid_renavam("86769597308"))
        self.assertFalse(is_valid_renavam("12345678901"))
        self.assertFalse(is_valid_renavam("1234567890a"))
        self.assertFalse(is_valid_renavam("12345678 901"))
        self.assertFalse(is_valid_renavam("12345678"))
        self.assertFalse(is_valid_renavam(""))
        self.assertFalse(is_valid_renavam("123456789012"))
        self.assertFalse(is_valid_renavam("abcdefghijk"))
        self.assertFalse(is_valid_renavam("12345678901!"))
        self.assertFalse(is_valid_renavam("00000000000"))
        self.assertFalse(is_valid_renavam("11111111111"))

    def test_symbols(self):
        self.assertTrue(is_valid_renavam("0063988496-2"))
        self.assertTrue(is_valid_renavam("0063988/496 2"))
        self.assertFalse(is_valid_renavam("0063988496_2"))

    def test_9_digits(self):
        self.assertTrue(is_valid_renavam("639884962"))
        self.assertTrue(is_valid_renavam(639884962))
        self.assertFalse(is_valid_renavam("0639884962"))
        self.assertFalse(is_valid_renavam("000000000"))

    def test_invalid_types(self):
        for value in (None, True, 639884962.0, -639884962, ["639884962"]):
            with self.subTest(value=value):
                self.assertFalse(is_valid_renavam(value))


class TestGenerateRENAVAM(TestCase):
    def test_generate_renavam(self):
        for _ in range(5000):
            self.assertIs(is_valid_renavam(generate_renavam()), True)

    def test_generate_renavam_draws_again(self):
        with patch(
            "brutils.renavam._random_digits",
            side_effect=["1111111111", "7202864966"],
        ):
            self.assertEqual(generate_renavam(), "72028649661")
