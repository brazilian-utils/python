from unittest import TestCase, main

from brutils import (
    capitalize,
    remove_accents,
)


class TestText(TestCase):
    def test_capitalize_with_words(self):
        self.assertEqual(
            capitalize("maria DE souza ltda", lower_case_words=[]),
            "Maria De Souza LTDA",
        )
        self.assertEqual(
            capitalize("empresa abc ltda", upper_case_words=["abc"]),
            "Empresa ABC Ltda",
        )

    def test_not_strings(self):
        self.assertEqual(capitalize(None), "")
        self.assertEqual(remove_accents(123), "")


if __name__ == "__main__":
    main()
