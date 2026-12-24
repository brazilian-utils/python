import json
from unittest import TestCase, main
from unittest.mock import patch

from scripts import municipality

NAMES = {
    "3127388": "Goianá",
    "2606200": "Goiana",
    "3100609": "Água Boa",
    "5100201": "Água Boa",
    "3500105": "Adamantina",
}
AREA_CODES = {
    "3127388": 32,
    "2606200": 81,
    "3100609": 33,
    "5100201": 66,
    "3500105": 18,
}
TEXT = json.dumps([{"id": int(c), "nome": n} for c, n in NAMES.items()])


class TestMunicipality(TestCase):
    def test_build(self):
        with (
            patch.object(municipality, "fetch", return_value=TEXT.encode()),
            patch.object(
                municipality, "fetch_area_codes", return_value=AREA_CODES
            ),
            patch.object(municipality, "MINIMUM", 5),
        ):
            self.assertEqual(
                municipality.build()["municipalities"],
                [
                    ["3500105", "Adamantina", 18],
                    ["5100201", "Água Boa", 66],
                    ["3100609", "Água Boa", 33],
                    ["2606200", "Goiana", 81],
                    ["3127388", "Goianá", 32],
                ],
            )

    def test_sources_with_different_municipalities(self):
        with self.assertRaisesRegex(ValueError, "'9999999'"):
            municipality.parse_municipalities(
                TEXT, {**AREA_CODES, "9999999": 11}
            )


if __name__ == "__main__":
    main()
