from unittest import TestCase, main

from brutils import (
    generate_legal_nature,
    get_legal_nature,
    get_legal_natures,
    get_legal_natures_by_category,
    is_valid_legal_nature,
    list_all_legal_nature,
)
from brutils.legal_nature import (
    CATEGORIES,
    LEGAL_NATURE,
    RETIRED_CODES,
    get_description,
    is_valid,
    list_all,
)


class TestNaturezaJuridica(TestCase):
    def test_is_valid_non_string(self):
        # When input is not string, returns False
        self.assertIs(is_valid(206.2), False)
        self.assertIs(is_valid(-2062), False)
        self.assertIs(is_valid(True), False)
        self.assertIs(is_valid(None), False)
        self.assertIs(is_valid([]), False)
        self.assertIs(is_valid({}), False)

    def test_is_valid_invalid_patterns(self):
        # Wrong length after normalization or contains no digits
        self.assertIs(is_valid(""), False)
        self.assertIs(is_valid("20"), False)
        self.assertIs(is_valid("20623"), False)
        self.assertIs(is_valid("abcd"), False)
        self.assertIs(is_valid("---"), False)
        self.assertIs(is_valid("2062a"), False)
        self.assertIs(is_valid("20-62"), False)
        self.assertIs(is_valid("206_2"), False)

    def test_is_valid_integer(self):
        self.assertIs(is_valid(2062), True)
        self.assertIs(is_valid(1234), False)

    def test_is_valid_formats_hyphen_and_plain(self):
        # Accept both "NNNN" and "NNN-N" formats
        self.assertTrue(is_valid("2062"))
        self.assertTrue(is_valid("206-2"))
        self.assertTrue(is_valid("101-5"))
        self.assertTrue(is_valid("1015"))

    def test_is_valid_known_codes_true(self):
        # A few known valid codes from different sections
        for code in (
            "1015",
            "2062",
            "2143",
            "2305",
            "3034",
            "3131",
            "3212",
            "4014",
            "5002",
        ):
            self.assertTrue(is_valid(code))

    def test_get_description_known(self):
        self.assertEqual(
            get_description("2062"), "Sociedade Empresária Limitada"
        )
        self.assertEqual(
            get_description("101-5"), "Órgão Público do Poder Executivo Federal"
        )
        self.assertEqual(get_description("2143"), "Cooperativa")
        self.assertEqual(
            get_description("5002"),
            "Organização Internacional e Outras Instituições Extraterritoriais",
        )

    def test_get_description_invalid(self):
        self.assertIsNone(get_description("9999"))
        self.assertIsNone(get_description("0000"))
        self.assertIsNone(get_description("20A2"))
        self.assertIsNone(get_description(None))  # type: ignore[arg-type]

    def test_table_integrity(self):
        # Dictionary should contain only 4-digit string keys and string descriptions
        for k, v in LEGAL_NATURE.items():
            self.assertIsInstance(k, str)
            self.assertTrue(
                k.isdigit() and len(k) == 4, msg=f"Invalid key: {k}"
            )
            self.assertIsInstance(v, str)
            self.assertTrue(len(v) > 0)

    def test_list_all_returns_copy(self):
        data = list_all()
        self.assertEqual(data["2062"], "Sociedade Empresária Limitada")
        data["2062"] = "X"
        self.assertEqual(LEGAL_NATURE["2062"], "Sociedade Empresária Limitada")


class TestLegalNatureTable(TestCase):
    def test_every_code(self):
        codes = list_all_legal_nature()

        self.assertEqual(len(codes), 100)

        for code in codes:
            self.assertIs(is_valid_legal_nature(code), True)
            self.assertEqual(
                get_legal_nature(code)["legacy"], code in RETIRED_CODES
            )

    def test_categories(self):
        def count(**kwargs):
            return sum(
                len(get_legal_natures_by_category(category, **kwargs))
                for category in CATEGORIES
            )

        self.assertEqual(count(), 92)
        self.assertEqual(count(include_legacy=True), 100)

    def test_existing_descriptions_do_not_change(self):
        # The old functions keep the text they always returned.
        self.assertEqual(list_all_legal_nature()["1139"], "Fundação Federal")

    def test_generate(self):
        for _ in range(500):
            self.assertIs(
                get_legal_nature(generate_legal_nature())["legacy"], False
            )


class TestGetLegalNatures(TestCase):
    def test_get_legal_natures(self):
        current = get_legal_natures()
        every = get_legal_natures(include_legacy=True)

        self.assertEqual(len(current), 92)
        self.assertEqual(len(every), 100)
        self.assertLess(current.items(), every.items())

        for code in every:
            with self.subTest(code=code):
                legal_nature = get_legal_nature(code)
                self.assertEqual(legal_nature["description"], every[code])
                self.assertIs(legal_nature["legacy"], code not in current)

    def test_returns_copy(self):
        get_legal_natures().clear()
        self.assertEqual(len(get_legal_natures()), 92)


if __name__ == "__main__":
    main()
