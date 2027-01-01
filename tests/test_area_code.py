from unittest import TestCase, main

from brutils import (
    get_area_code_by_municipality_code,
    get_area_code_info,
    get_area_codes_by_state,
    get_municipalities_by_area_code,
)
from brutils._internals import _load_data


class TestAreaCode(TestCase):
    def test_area_codes(self):
        area_codes = _load_data("area_codes")
        total = 0

        self.assertEqual(len(area_codes), 67)

        for area_code, ufs in area_codes.items():
            self.assertEqual(get_area_code_info(area_code)["state_codes"], ufs)

            municipalities = get_municipalities_by_area_code(area_code)
            total += len(municipalities)
            self.assertEqual(
                {m["state_code"] for m in municipalities}, set(ufs)
            )

            for uf in ufs:
                self.assertIn(int(area_code), get_area_codes_by_state(uf))

        # Every municipality has exactly one area code.
        self.assertEqual(total, 5571)

    def test_get_area_code_by_municipality_code(self):
        self.assertEqual(get_area_code_by_municipality_code(3550308), 11)
        self.assertIsNone(get_area_code_by_municipality_code("0000000"))


if __name__ == "__main__":
    main()
