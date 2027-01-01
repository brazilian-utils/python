from unittest import TestCase, main
from unittest.mock import patch

from scripts import nbs

CSV = (
    "NBS 2.0;DESCRIÇÃO\r\n"
    "1.01;Serviços de construção\r\n"
    '1.0102.00.00;"Serviços ""x"";\ny"\r\n'
    "1.0101.11.00;Serviços de  edificações \r\n"
    "1.0103.00.00;\r\n"
    "\r\n"
)


class TestNbs(TestCase):
    def test_build(self):
        with (
            patch.object(nbs, "fetch", return_value=CSV.encode("cp1252")),
            patch.object(nbs, "MINIMUM", 2),
        ):
            table = nbs.build()["nbs"]

        self.assertEqual(
            list(table.items()),
            [
                ("101011100", "Serviços de edificações"),
                ("101020000", 'Serviços "x"; y'),
            ],
        )

    def test_changed_header(self):
        with self.assertRaisesRegex(ValueError, "unexpected header"):
            nbs.parse_nbs("NBS 3.0;DESCRIÇÃO\r\n")


if __name__ == "__main__":
    main()
