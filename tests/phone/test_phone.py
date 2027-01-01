from unittest import TestCase, main

from brutils import get_area_code_info
from brutils.phone import (
    _is_valid_landline,
    _is_valid_mobile,
    format_phone,
    generate,
    is_valid,
    is_valid_mobile_phone,
    is_valid_service_phone,
    remove_international_dialing_code,
    remove_symbols_phone,
)


class TestPhone(TestCase):
    def test_remove_symbols_phone(self):
        # When the string empty, it returns an empty string
        self.assertEqual(remove_symbols_phone(""), "")

        # When there are no symbols to remove, it returns the same string
        self.assertEqual(remove_symbols_phone("21994029275"), "21994029275")

        # When there are symbols to remove, it returns the string without
        # symbols
        self.assertEqual(remove_symbols_phone("(21)99402-9275"), "21994029275")
        self.assertEqual(remove_symbols_phone("(21)2569-6969"), "2125696969")

        # When there are extra symbols, it only removes the specified symbols
        self.assertEqual(
            remove_symbols_phone("(21) 99402-9275!"), "21994029275!"
        )

        # When the string contains non-numeric characters, it returns the
        # string without the specified symbols
        self.assertEqual(remove_symbols_phone("(21)ABC-DEF"), "21ABCDEF")

        # When the phone number contains a plus symbol and spaces, they are
        # removed
        self.assertEqual(
            remove_symbols_phone("+55 21 99402-9275"), "5521994029275"
        )

        # When the phone number contains multiple spaces, all are removed
        self.assertEqual(
            remove_symbols_phone("55 21  99402 9275"), "5521994029275"
        )

        # When the phone number contains a mixture of all specified symbols,
        # all are removed
        self.assertEqual(
            remove_symbols_phone("+55 (21) 99402-9275"), "5521994029275"
        )

    def test_format_phone_number(self):
        # When is a invalid number
        self.assertEqual(format_phone("333333"), None)

        # When is a mobile number
        self.assertEqual(format_phone("21994029275"), "(21)99402-9275")
        self.assertEqual(format_phone("21994029275"), "(21)99402-9275")
        self.assertEqual(format_phone("21994029275"), "(21)99402-9275")
        self.assertEqual(format_phone("11994029275"), "(11)99402-9275")

        # When is a landline number
        self.assertEqual(format_phone("1928814933"), "(19)2881-4933")
        self.assertEqual(format_phone("1938814933"), "(19)3881-4933")
        self.assertEqual(format_phone("1948814933"), "(19)4881-4933")
        self.assertEqual(format_phone("1958814933"), "(19)5881-4933")
        self.assertEqual(format_phone("3333333333"), "(33)3333-3333")

    def test_generate(self):
        for _ in range(25):
            with self.subTest():
                no_type_phone_generated = generate()
                self.assertIs(is_valid(no_type_phone_generated), True)
                mobile_phone_generated = generate("mobile")
                self.assertIs(_is_valid_mobile(mobile_phone_generated), True)
                landline_phone_generated = generate("landline")
                self.assertIs(
                    _is_valid_landline(landline_phone_generated), True
                )

    def test_mobile_phone_version(self):
        for version, expected in (
            (1, True),
            (None, True),
            (2, False),
            (3, False),
            ("2", False),
        ):
            with self.subTest(version=version):
                self.assertIs(
                    is_valid_mobile_phone("11700123456", version), expected
                )

    def test_remove_international_dialing_code(self):
        # When the phone number does not have the international code,
        # return the same phone number
        self.assertEqual(
            remove_international_dialing_code("21994029275"), "21994029275"
        )
        self.assertEqual(
            remove_international_dialing_code("55994024478"), "55994024478"
        )
        self.assertEqual(
            remove_international_dialing_code("994024478"), "994024478"
        )

        # When the phone number has the international code,
        # return phone number without international code
        self.assertEqual(
            remove_international_dialing_code("5521994029275"), "21994029275"
        )
        self.assertEqual(
            remove_international_dialing_code("+5521994029275"), "+21994029275"
        )
        self.assertEqual(
            remove_international_dialing_code("+5555994029275"), "+55994029275"
        )
        self.assertEqual(
            remove_international_dialing_code("5511994029275"), "11994029275"
        )

    def test_generate_service(self):
        for _ in range(100):
            phone = generate("service")

            with self.subTest(phone=phone):
                self.assertIs(is_valid_service_phone(phone), True)

    def test_generate_uses_existing_area_codes(self):
        for _ in range(100):
            phone = generate()

            with self.subTest(phone=phone):
                self.assertIsNotNone(get_area_code_info(phone[:2]))

    def test_accept(self):
        landline, mobile, service = "1130000000", "11987654321", "08001234567"

        for phone, type in (
            (landline, "landline"),
            (mobile, "mobile"),
            (service, "service"),
        ):
            for accept in ("landline", "mobile", "service"):
                with self.subTest(phone=phone, accept=accept):
                    self.assertIs(
                        is_valid(phone, accept=[accept]), accept == type
                    )

            self.assertIs(is_valid(phone, accept=[]), False)

        self.assertIs(is_valid(service), False)
        self.assertIs(is_valid(mobile, "landline", ["mobile"]), True)
        self.assertIs(is_valid("(11) 98765-4321"), False)
        self.assertIs(is_valid("(11) 98765-4321", accept=["mobile"]), True)

        self.assertIs(is_valid(mobile, accept="mobile"), True)
        self.assertIs(is_valid(mobile, accept="landline"), False)

        for accept in (5, True, {}):
            with self.subTest(accept=accept):
                self.assertIs(is_valid(mobile, accept=accept), True)
                self.assertIs(is_valid(service, accept=accept), False)

    def test_version(self):
        satellite = "11700123456"

        self.assertIs(is_valid("(11) 98765-4321", version=2), True)
        self.assertIs(is_valid("1130000000", version=2), True)
        self.assertIs(is_valid("11987654321", "landline", version=2), False)
        self.assertIs(is_valid(satellite, version=1), True)
        self.assertIs(is_valid(satellite, version=2), False)
        self.assertIs(is_valid(satellite), False)


class TestFormatPhoneMask(TestCase):
    def test_format_subscriber_number(self):
        for phone, expected in (
            ("994029275", "99402-9275"),
            ("99402-9275", "99402-9275"),
            ("99402", "99402"),
            ("994029", "99402-9"),
            (994029275, "99402-9275"),
        ):
            with self.subTest(phone=phone):
                self.assertEqual(format_phone(phone, mask="sn"), expected)
                self.assertIsNone(format_phone(phone))

    def test_format_with_area_code(self):
        for phone, expected in (
            ("21994029275", "(21) 99402-9275"),
            ("+55 21 99402-9275", "(21) 99402-9275"),
            ("1928814933", "(19) 2881-4933"),
            ("(33)3333-3333", "(33) 3333-3333"),
            ("219", "(21) 9"),
        ):
            with self.subTest(phone=phone):
                self.assertEqual(format_phone(phone, mask="nanp"), expected)

    def test_format_with_country_code(self):
        for phone, international, e164 in (
            ("21994029275", "+55 21 99402-9275", "+5521994029275"),
            ("5521994029275", "+55 21 99402-9275", "+5521994029275"),
            ("1928814933", "+55 19 2881-4933", "+551928814933"),
            ("0800 123 4567", "0800 123 4567", "0800 123 4567"),
            ("", "", ""),
        ):
            with self.subTest(phone=phone):
                self.assertEqual(
                    format_phone(phone, mask="international"), international
                )
                self.assertEqual(format_phone(phone, mask="e164"), e164)

    def test_format_service(self):
        for phone, expected, obfuscated in (
            ("08001234567", "0800 123 4567", "0800 *** **67"),
            ("+55 4004-1234", "4004-1234", "4004-**34"),
            ("190", "190", "190"),
            ("21994029275", "21994029275", "*" * 11),
            ("558001234567", "558001234567", "*" * 12),
        ):
            with self.subTest(phone=phone):
                self.assertEqual(format_phone(phone, mask="service"), expected)
                self.assertEqual(
                    format_phone(phone, mask="service", obfuscate=True),
                    obfuscated,
                )

    def test_format_auto(self):
        for phone, expected in (
            ("994029275", "99402-9275"),
            ("21994029275", "(21) 99402-9275"),
            ("+5521994029275", "+55 21 99402-9275"),
            ("08001234567", "0800 123 4567"),
            ("190", "190"),
        ):
            with self.subTest(phone=phone):
                self.assertEqual(format_phone(phone, mask="auto"), expected)

    def test_format_obfuscate(self):
        for mask, mobile, landline in (
            ("nanp", "(21) *****-**75", "(19) ****-**33"),
            ("international", "+55 21 *****-**75", "+55 19 ****-**33"),
            ("e164", "+5521*******75", "+5519******33"),
        ):
            with self.subTest(mask=mask):
                self.assertEqual(
                    format_phone("21994029275", mask, obfuscate=True), mobile
                )
                self.assertEqual(
                    format_phone("1928814933", mask, obfuscate=True), landline
                )

        self.assertEqual(
            format_phone("994029275", obfuscate=True), "*****-**75"
        )

    def test_format_nothing(self):
        for phone in ("", "abc", None, -1, 1.5, True):
            for mask in ("sn", "nanp", "international", "e164", "auto"):
                with self.subTest(phone=phone, mask=mask):
                    self.assertEqual(format_phone(phone, mask), "")


if __name__ == "__main__":
    main()
