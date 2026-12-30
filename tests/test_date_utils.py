from datetime import date, datetime, timedelta
from unittest import TestCase

from num2words import num2words

from brutils import (
    convert_date_to_text,
    convert_date_to_words,
    get_holidays,
)
from brutils.data.enums.months import MonthsEnum
from brutils.date_utils import is_holiday


class TestIsHoliday(TestCase):
    def test_every_day(self):
        for year in (1900, 2024, 2099):
            for args in ((), ("SP",), ("rj",), (" BA ",)):
                holidays = {
                    holiday["date"] for holiday in get_holidays(year, *args)
                }
                day = date(year, 1, 1)

                while day.year == year:
                    with self.subTest(day=day, args=args):
                        self.assertIs(is_holiday(day, *args), day in holidays)

                    day += timedelta(days=1)

    def test_datetime(self):
        self.assertIs(is_holiday(datetime(2024, 1, 1, 23, 59)), True)
        self.assertIs(is_holiday(datetime(2024, 1, 2)), False)

    def test_state(self):
        # Revolução Constitucionalista (SP)
        self.assertIs(is_holiday(date(2024, 7, 9), uf="SP"), True)
        self.assertIs(is_holiday(date(2024, 7, 9), uf="RJ"), False)
        self.assertIs(is_holiday(date(2024, 7, 9)), False)

    def test_optional_and_religious(self):
        self.assertIs(is_holiday(date(2024, 2, 13)), True)  # Carnaval
        self.assertIs(is_holiday(date(2024, 5, 30)), True)  # Corpus Christi
        self.assertIs(is_holiday(date(2024, 3, 31)), True)  # Páscoa

    def test_invalid(self):
        self.assertIs(is_holiday(), False)
        self.assertIs(is_holiday(None), False)
        self.assertIs(is_holiday("2024-01-01"), False)
        self.assertIs(is_holiday(date(2024, 1, 1), uf="XX"), False)
        self.assertIs(is_holiday(date(2024, 1, 1), uf=35), False)
        self.assertIs(is_holiday(date(2024, 1, 1), uf=None), False)
        self.assertIs(is_holiday(date(1899, 12, 25)), False)
        self.assertIs(is_holiday(date(2100, 12, 25)), False)


class TestNum2Words(TestCase):
    def test_num_conversion(self) -> None:
        """
        Smoke test of the num2words library.
        This test is used to guarantee that our dependency still works.
        """
        self.assertEqual(num2words(30, lang="pt-br"), "trinta")
        self.assertEqual(num2words(42, lang="pt-br"), "quarenta e dois")
        self.assertEqual(
            num2words(2024, lang="pt-br"), "dois mil e vinte e quatro"
        )
        self.assertEqual(num2words(0, lang="pt-br"), "zero")
        self.assertEqual(num2words(-1, lang="pt-br"), "menos um")


class TestConvertDateToText(TestCase):
    def test_convert_date_to_text(self):
        self.assertEqual(
            convert_date_to_text("15/08/2024"),
            "Quinze de agosto de dois mil e vinte e quatro",
        )
        self.assertEqual(
            convert_date_to_text("01/01/2000"),
            "Primeiro de janeiro de dois mil",
        )
        self.assertEqual(
            convert_date_to_text("31/12/1999"),
            "Trinta e um de dezembro de mil novecentos e noventa e nove",
        )

        self.assertIsNone(convert_date_to_text("30/02/2020"), None)
        self.assertIsNone(convert_date_to_text("30/00/2020"), None)
        self.assertIsNone(convert_date_to_text("30/02/2000"), None)
        self.assertIsNone(convert_date_to_text("50/09/2000"), None)
        self.assertIsNone(convert_date_to_text("25/15/2000"), None)
        self.assertIsNone(convert_date_to_text("29/02/2019"), None)

        # Invalid date pattern.
        self.assertIsNone(convert_date_to_text("Invalid"))
        self.assertIsNone(convert_date_to_text("25/1/2020"))
        self.assertIsNone(convert_date_to_text("1924/08/20"))
        self.assertIsNone(convert_date_to_text("5/09/2020"))
        self.assertIsNone(convert_date_to_text("00/09/2020"))
        self.assertIsNone(convert_date_to_text("32/09/2020"))

        self.assertEqual(
            convert_date_to_text("29/02/2020"),
            "Vinte e nove de fevereiro de dois mil e vinte",
        )
        self.assertEqual(
            convert_date_to_text("01/01/1900"),
            "Primeiro de janeiro de mil e novecentos",
        )

    months_year = [
        (1, "janeiro"),
        (2, "fevereiro"),
        (3, "marco"),
        (4, "abril"),
        (5, "maio"),
        (6, "junho"),
        (7, "julho"),
        (8, "agosto"),
        (9, "setembro"),
        (10, "outubro"),
        (11, "novembro"),
        (12, "dezembro"),
    ]

    def testMonthEnum(self):
        for number_month, name_month in self.months_year:
            month = MonthsEnum(number_month)
            self.assertEqual(month.month_name, name_month)


class TestConvertDateToWords(TestCase):
    def test_full(self):
        expected = "primeiro de março de dois mil e vinte e quatro"

        for value in (
            "01/03/2024",
            "2024-03-01",
            date(2024, 3, 1),
            datetime(2024, 3, 1, 23, 59),
        ):
            with self.subTest(value=value):
                self.assertEqual(convert_date_to_words(value), expected)

    def test_month(self):
        self.assertEqual(
            convert_date_to_words("01/03/2024", style="month"),
            "1º de março de 2024",
        )
        self.assertEqual(
            convert_date_to_words("25/12/2023", style="month"),
            "25 de dezembro de 2023",
        )

    def test_weekday(self):
        weekdays = [
            convert_date_to_words(date(2024, 1, day), "month", weekday=True)
            for day in range(1, 8)
        ]

        self.assertEqual(
            [words.split(",")[0] for words in weekdays],
            [
                "segunda-feira",
                "terça-feira",
                "quarta-feira",
                "quinta-feira",
                "sexta-feira",
                "sábado",
                "domingo",
            ],
        )

    def test_unknown_options_are_ignored(self):
        self.assertEqual(
            convert_date_to_words("01/03/2024", style="foo", weekday="x"),
            "primeiro de março de dois mil e vinte e quatro",
        )

    def test_invalid(self):
        for value in (
            None,
            20240301,
            "",
            "1/3/2024",
            "2024/03/01",
            "31/02/2024",
            "29/02/2023",
            "01/01/0000",
            "01/03/2024 ",
        ):
            with self.subTest(value=value):
                self.assertEqual(convert_date_to_words(value), "")
