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

    def test_capitalize_me_attached_to_a_designation(self):
        for text, expected in (
            ("fulano comércio ltda-me", "Fulano Comércio LTDA-ME"),
            ("fulano s/a-me", "Fulano S/A-ME"),
            ("fulano ltda-me epp", "Fulano LTDA-ME EPP"),
            ("fulano ltda-me centro", "Fulano LTDA-Me Centro"),
            ("diga-me", "Diga-Me"),
            ("-me", "-Me"),
        ):
            self.assertEqual(capitalize(text), expected)

        self.assertEqual(
            capitalize("fulano ltda-me", upper_case_words=["ME"]),
            "Fulano Ltda-ME",
        )

    def test_not_strings(self):
        self.assertEqual(capitalize(None), "")
        self.assertEqual(remove_accents(123), "")


if __name__ == "__main__":
    main()
