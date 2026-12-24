from unittest import TestCase, main

from brutils import (
    is_valid_cei,
    is_valid_cno,
)


class TestCeiAndCno(TestCase):
    def test_same_algorithm(self):
        for value in ("11.583.00249/85", "110840168062", "110840168063"):
            self.assertIs(is_valid_cei(value), is_valid_cno(value))


if __name__ == "__main__":
    main()
