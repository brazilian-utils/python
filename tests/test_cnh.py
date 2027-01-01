from unittest import TestCase
from unittest.mock import patch

from brutils import generate_cnh
from brutils.cnh import is_valid_cnh


class TestCNH(TestCase):
    def test_is_valid_cnh(self):
        self.assertFalse(is_valid_cnh("22222222222"))
        self.assertFalse(is_valid_cnh("ABC70304734"))
        self.assertFalse(is_valid_cnh("6619558737912"))
        self.assertTrue(is_valid_cnh("097703047-34"))
        self.assertTrue(is_valid_cnh("09770304734"))
        self.assertTrue(is_valid_cnh(" 097 703.047/34 "))
        self.assertFalse(is_valid_cnh("A09770304734"))
        self.assertFalse(is_valid_cnh("09770304735"))
        self.assertFalse(is_valid_cnh(""))
        self.assertIs(is_valid_cnh(9770304734), False)
        self.assertIs(is_valid_cnh(None), False)


class TestGenerateCNH(TestCase):
    def test_generate_cnh(self):
        for _ in range(5000):
            self.assertIs(is_valid_cnh(generate_cnh()), True)

    def test_generate_cnh_draws_again(self):
        with patch(
            "brutils.cnh._random_digits", side_effect=["111111111", "976256556"]
        ):
            self.assertEqual(generate_cnh(), "97625655678")

    def test_first_remainder_of_10(self):
        # 2 is subtracted from the second remainder
        with patch("brutils.cnh._random_digits", return_value="752062645"):
            self.assertEqual(generate_cnh(), "75206264506")

        self.assertIs(is_valid_cnh("75206264506"), True)
        self.assertIs(is_valid_cnh("75206264508"), False)
