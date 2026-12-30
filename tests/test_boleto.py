from datetime import date, datetime
from unittest import TestCase, main

from brutils import (
    generate_boleto,
    get_boleto_info,
    is_valid_boleto,
)
from brutils.boleto import _collection_checksum


class TestBoleto(TestCase):
    def test_wrong_check_digits(self):
        # One wrong digit in each block of a collection slip
        for boleto in (
            "846100000005246100291102005460339004695895061080",
            generate_boleto("arrecadacao"),
        ):
            for position in (11, 23, 35, 47):
                digit = (int(boleto[position]) + 1) % 10
                changed = f"{boleto[:position]}{digit}{boleto[position + 1 :]}"
                self.assertIs(is_valid_boleto(changed), False)

    def test_collection_slip_check_digits(self):
        self.assertEqual(
            {_collection_checksum(str(n), "8") for n in range(200)},
            set(range(10)),
        )
        # Remainders 0 and 1 are the digit 0, and remainder 10 is the digit 1
        self.assertEqual(_collection_checksum("0", "9"), 0)
        self.assertEqual(_collection_checksum("5", "9"), 1)

    def test_reference_date_defaults_to_today(self):
        boleto = self._with_factor("1000")

        self.assertEqual(
            get_boleto_info(boleto), get_boleto_info(boleto, date.today())
        )
        self.assertEqual(
            get_boleto_info(boleto, "2001-01-01"), get_boleto_info(boleto)
        )

    def test_due_date_that_python_cannot_represent(self):
        info = get_boleto_info(self._with_factor("9999"), date.max)

        self.assertIsNone(info["expiration_date"])

    def test_generate(self):
        for _ in range(500):
            bank_slip = generate_boleto()
            self.assertRegex(bank_slip, r"^[0-9]{47}$")
            self.assertIs(is_valid_boleto(bank_slip), True)

            collection_slip = generate_boleto("arrecadacao")
            self.assertRegex(collection_slip, r"^8[0-9]{47}$")
            self.assertIs(is_valid_boleto(collection_slip), True)

    def test_due_date_factor_restarts(self):
        # Factor 1000 is 2000-07-03 and, after the restart, 2025-02-22.
        boleto = self._with_factor("1000")

        for reference_date, expected in (
            (date(2001, 1, 1), date(2000, 7, 3)),
            (date(2025, 1, 1), date(2025, 2, 22)),
            (datetime(2026, 6, 1, 12, 30), date(2025, 2, 22)),
        ):
            info = get_boleto_info(boleto, reference_date)
            self.assertEqual(info["expiration_date"], expected)
            self.assertIs(type(info["expiration_date"]), date)

    def test_due_date_outside_the_window(self):
        # In 2010, factor 1000 is 3469 days before or 5531 days after: both
        # are outside the FEBRABAN window, and the closest date is used.
        info = get_boleto_info(self._with_factor("1000"), date(2010, 1, 1))
        self.assertEqual(info["expiration_date"], date(2000, 7, 3))

    def test_without_due_date(self):
        info = get_boleto_info(self._with_factor("0000"))
        self.assertIsNone(info["expiration_date"])

    def test_bank_slip_of_a_bank_that_starts_with_8(self):
        self.assertEqual(
            get_boleto_info("85891682881796323208159286736067334747960134083"),
            {
                "amount": 7960134083,
                "expiration_date": date(2031, 12, 2),
                "bank_code": "858",
            },
        )

    def _with_factor(self, factor):
        """Return a barcode with a due date factor."""
        base = f"0019{factor}" + "0" * 35

        return next(
            barcode
            for barcode in (
                f"{base[:4]}{digit}{base[4:]}" for digit in range(10)
            )
            if is_valid_boleto(barcode)
        )


if __name__ == "__main__":
    main()
