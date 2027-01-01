from unittest import TestCase, main

from brutils import (
    generate_suframa,
    is_valid_suframa,
)


class TestSuframa(TestCase):
    def test_generate(self):
        for _ in range(1000):
            suframa = generate_suframa()
            self.assertRegex(suframa, r"^[0-9]{9}$")
            self.assertIs(is_valid_suframa(suframa), True)


if __name__ == "__main__":
    main()
