from datetime import date, datetime
from unittest import TestCase, main

from brutils import (
    add_business_days,
    difference_in_business_days,
    get_holidays,
    is_business_day,
    sub_business_days,
)
from brutils.data.enums import UF


class TestGetHolidays(TestCase):
    def test_national(self):
        self.assertEqual(
            [
                (holiday["date"].isoformat(), holiday["name"], holiday["type"])
                for holiday in get_holidays(2024)
            ],
            [
                ("2024-01-01", "Ano novo", "national"),
                ("2024-02-12", "Carnaval (segunda-feira)", "optional"),
                ("2024-02-13", "Carnaval (terça-feira)", "optional"),
                ("2024-03-29", "Sexta-feira Santa", "national"),
                ("2024-03-31", "Páscoa", "religious"),
                ("2024-04-21", "Tiradentes", "national"),
                ("2024-05-01", "Dia do trabalhador", "national"),
                ("2024-05-30", "Corpus Christi", "optional"),
                ("2024-09-07", "Independência do Brasil", "national"),
                ("2024-10-06", "Eleições (primeiro turno)", "national"),
                ("2024-10-12", "Nossa Senhora Aparecida", "national"),
                ("2024-11-02", "Finados", "national"),
                ("2024-11-15", "Proclamação da República", "national"),
                ("2024-11-20", "Dia da Consciência Negra", "national"),
                ("2024-12-25", "Natal", "national"),
            ],
        )

    def test_state(self):
        def list_state_holidays(year, uf):
            return [
                (holiday["date"].isoformat(), holiday["name"])
                for holiday in get_holidays(year, uf)
                if holiday["type"] == "state"
            ]

        self.assertEqual(
            list_state_holidays(2024, " sp "),
            [("2024-07-09", "Revolução Constitucionalista")],
        )
        # Moved to the next Sunday
        self.assertEqual(
            list_state_holidays(2024, "SC"),
            [
                ("2024-08-11", "Dia do Estado de Santa Catarina"),
                ("2024-12-01", "Dia de Santa Catarina de Alexandria"),
            ],
        )
        # From Thursday to Friday
        self.assertIn(
            ("2023-12-01", "Dia Estadual do Evangélico"),
            list_state_holidays(2023, "AL"),
        )
        # An optional national holiday that is a state one in Rio de Janeiro
        self.assertIn(
            ("2024-02-13", "Carnaval (terça-feira)"),
            list_state_holidays(2024, "RJ"),
        )

    def test_election_year(self):
        def get_election(year):
            return [
                holiday["date"]
                for holiday in get_holidays(year)
                if holiday["name"].startswith("Eleições")
            ]

        self.assertEqual(get_election(2020), [date(2020, 11, 15)])
        self.assertEqual(get_election(2022), [date(2022, 10, 2)])
        self.assertEqual(get_election(2023), [])

    def test_every_year(self):
        for args in [(), *((uf,) for uf in UF.names)]:
            for year in range(1900, 2100):
                holidays = [
                    holiday["date"] for holiday in get_holidays(year, *args)
                ]
                self.assertEqual(holidays, sorted(holidays))
                self.assertTrue(all(day.year == year for day in holidays))

    def test_invalid(self):
        for args in (
            (),
            (1899,),
            (2100,),
            ("2024",),
            (None,),
            (2024, "XX"),
            (2024, None),
        ):
            self.assertEqual(get_holidays(*args), [])


class TestBusinessDays(TestCase):
    def test_is_business_day(self):
        for day, kwargs, expected in (
            (date(2024, 7, 8), {}, True),
            (date(2024, 7, 9), {}, True),
            (date(2024, 7, 9), {"uf": "sp"}, False),
            (date(2024, 7, 6), {}, False),
            (date(2024, 7, 6), {"include_saturday": True}, True),
            (date(2024, 7, 7), {"include_saturday": True}, False),
            (date(2024, 9, 7), {"include_saturday": True}, False),
            (date(2024, 2, 12), {}, False),
            (date(2024, 2, 12), {"include_optional": False}, True),
            (date(2024, 2, 13), {"include_optional": False, "uf": "RJ"}, False),
            (datetime(2024, 12, 25, 23, 59), {}, False),
            (date(2024, 7, 8), {"uf": "XX"}, False),
            (date(2024, 7, 8), {"uf": None}, False),
            (date(1899, 12, 29), {}, False),
            ("2024-07-08", {}, False),
        ):
            with self.subTest(day=day, kwargs=kwargs):
                self.assertIs(is_business_day(day, **kwargs), expected)

    def test_add_and_sub(self):
        self.assertEqual(
            add_business_days(date(2024, 12, 24), 1), date(2024, 12, 26)
        )
        self.assertEqual(
            sub_business_days(date(2024, 12, 26), 1), date(2024, 12, 24)
        )
        self.assertEqual(
            add_business_days(date(2024, 12, 26), -1), date(2024, 12, 24)
        )
        self.assertEqual(
            add_business_days(date(2024, 12, 25), 0), date(2024, 12, 25)
        )
        self.assertEqual(
            add_business_days(datetime(2024, 7, 5, 9, 30), 2, "SP"),
            datetime(2024, 7, 10, 9, 30),
        )

    def test_include_optional_none_is_the_default(self):
        carnaval = date(2024, 2, 13)

        self.assertIs(is_business_day(carnaval, include_optional=None), False)
        self.assertEqual(
            add_business_days(date(2024, 2, 9), 1, include_optional=None),
            date(2024, 2, 14),
        )

    def test_add_out_of_range(self):
        self.assertIsNone(add_business_days(date(2099, 12, 31), 1))
        self.assertIsNone(sub_business_days(date(1900, 1, 1), 1))

    def test_difference(self):
        later, earlier = date(2024, 12, 31), date(2024, 12, 23)

        self.assertEqual(difference_in_business_days(later, earlier), 5)
        self.assertEqual(difference_in_business_days(earlier, later), -5)
        self.assertEqual(difference_in_business_days(later, later), 0)

        for amount in (1, 7, 40):
            self.assertEqual(
                difference_in_business_days(
                    add_business_days(earlier, amount), earlier
                ),
                amount,
            )

    def test_invalid(self):
        day = date(2024, 7, 8)

        self.assertIsNone(add_business_days("2024-07-08", 1))
        self.assertIsNone(add_business_days(day, 1.5))
        self.assertEqual(add_business_days(day, 1.0), add_business_days(day, 1))
        self.assertIsNone(sub_business_days(day, "1"))
        self.assertIsNone(add_business_days(day, 1, "XX"))
        self.assertIsNone(difference_in_business_days(day, None))
        self.assertIsNone(difference_in_business_days(day, day, "XX"))
        self.assertIsNone(add_business_days(day, 1, None))
        self.assertIsNone(sub_business_days(day, 1, None))
        self.assertIsNone(difference_in_business_days(day, day, None))


if __name__ == "__main__":
    main()
