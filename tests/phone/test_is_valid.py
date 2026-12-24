from unittest import TestCase, main

from brutils import get_area_code_info
from brutils.phone import is_valid

LANDLINE = "1938814933"
MOBILE = "11994029275"
SERVICE = "08001234567"


class TestIsValid(TestCase):
    def test_default(self):
        self.assertIs(is_valid(LANDLINE), True)
        self.assertIs(is_valid(MOBILE), True)
        self.assertIs(is_valid(SERVICE), False)

    def test_accept_a_type(self):
        for phone, phone_type in (
            (LANDLINE, "landline"),
            (MOBILE, "mobile"),
            (SERVICE, "service"),
        ):
            for type in ("landline", "mobile", "service"):
                with self.subTest(phone=phone, type=type):
                    self.assertIs(is_valid(phone, type), type == phone_type)

    def test_integer(self):
        self.assertIs(is_valid(11994029275), True)
        self.assertIs(is_valid(190, "service"), True)
        self.assertIs(is_valid(True), False)
        self.assertIs(is_valid(None), False)

    def test_unknown_type(self):
        for accept in ("other", ["other"], ""):
            self.assertIs(is_valid(MOBILE, accept), False)

    def test_version(self):
        self.assertIs(is_valid("11700123456"), True)
        self.assertIs(is_valid("11700123456", version=2), False)
        self.assertIs(is_valid(MOBILE, version=2), True)

    def test_symbols_and_country_code(self):
        for phone in (
            "(11) 99402-9275",
            "+55 11 99402-9275",
            "0055 (11) 99402.9275",
            "5511994029275",
            "+55 (19) 3881-4933",
        ):
            with self.subTest(phone=phone):
                self.assertIs(is_valid(phone), True)

    def test_area_code(self):
        for code in range(100):
            area_code = f"{code:02d}"

            with self.subTest(area_code=area_code):
                exists = get_area_code_info(area_code) is not None
                self.assertIs(is_valid(f"{area_code}994029275"), exists)
                self.assertIs(is_valid(f"{area_code}38814933"), exists)

    def test_first_digit(self):
        for digit in "0123456789":
            with self.subTest(digit=digit):
                self.assertIs(is_valid(f"11{digit}94029275"), digit in "789")
                self.assertIs(is_valid(f"11{digit}8814933"), digit in "23456")

    def test_invalid(self):
        for phone in (
            "",
            "119940",
            "119940292751",
            "11994029275x",
            "11_994029275",
            None,
        ):
            with self.subTest(phone=phone):
                self.assertIs(is_valid(phone), False)


if __name__ == "__main__":
    main()
