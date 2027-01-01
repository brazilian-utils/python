from unittest import TestCase, main

from brutils import (
    get_bank_by_code,
    get_bank_by_ispb,
    get_banks,
)


class TestBank(TestCase):
    def test_get_banks(self):
        banks = get_banks()

        self.assertGreater(len(banks), 400)

        for bank in banks:
            self.assertRegex(bank["code"], r"^[0-9]{3}$")
            self.assertRegex(bank["ispb"], r"^[0-9A-Z]{8}$")
            self.assertTrue(bank["name"])

    def test_results_are_copies(self):
        get_banks()[0]["name"] = "changed"
        get_bank_by_code("001")["name"] = "changed"

        self.assertEqual(get_banks()[0]["name"], "Banco do Brasil S.A.")
        self.assertEqual(get_bank_by_ispb("00000000"), get_bank_by_code("001"))


if __name__ == "__main__":
    main()
