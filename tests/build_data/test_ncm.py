import json
from datetime import date
from unittest import TestCase, main
from unittest.mock import patch

from scripts import ncm


def item(code, start="01/04/2022", end="31/12/9999"):
    return {"Codigo": code, "Data_Inicio": start, "Data_Fim": end}


def dump(*items):
    return json.dumps({"Nomenclaturas": items})


class TestNcm(TestCase):
    def test_codes_in_force(self):
        text = dump(
            item("0101.29.00"),
            item("0101.21.00", end="01/01/2026"),
            item("0101.21.00", end="01/01/2026"),
            item("0101.30.00", end="31/12/2025"),
            item("0101.90.00", start="02/01/2026"),
            item("01"),
            item("0101.2"),
        )

        self.assertEqual(
            ncm.parse_ncm(text, date(2026, 1, 1)), ["01012100", "01012900"]
        )

    def test_invalid_date(self):
        with self.assertRaisesRegex(ValueError, "not a dd/mm/yyyy date"):
            ncm.parse_ncm(dump(item("0101.29.00", end="")), date(2026, 1, 1))

    def test_build(self):
        text = dump(item("0101.29.00")).encode()

        with patch.object(ncm, "fetch", return_value=text):
            with self.assertRaisesRegex(ValueError, "ncm: 1 entries"):
                ncm.build()

            with patch.object(ncm, "MINIMUM", 1):
                self.assertEqual(ncm.build(), {"ncm": ["01012900"]})


if __name__ == "__main__":
    main()
