import zlib
from unittest import TestCase, main
from unittest.mock import patch

from scripts import legal_nature

PAGE = (
    # Two pieces of a line, out of order, and the line above them
    "BT 1 0 0 1 90 700.04 Tm [(\\323rg\\343o P\\372blico)-5( \\(X\\))] TJ ET\n"
    "BT 1 0 0 1 50 700 Tm (101-5 - ) Tj ET\n"
    "BT 1 0 0 1 50 720 Tm (1. Administra\\347\\343o P\\372blica) Tj ET\n"
    "BT 1 0 0 1 50 680 Tm (327-1 - Frente  Plebiscit\\341ria ou Referendaria)"
    " Tj ET\n"
    "BT (no position) Tj ET"
)


def make_pdf(page):
    return (
        b"%PDF\nstream\nnot compressed\nendstream\nstream\r\n"
        + zlib.compress(page.encode("latin-1"))
        + b"\nendstream\n"
    )


class TestLegalNature(TestCase):
    def test_read_pdf_lines(self):
        self.assertEqual(
            legal_nature.read_pdf_lines(make_pdf(PAGE)),
            [
                "1. Administração Pública",
                "101-5 - Órgão Público (X)",
                "327-1 - Frente  Plebiscitária ou Referendaria",
            ],
        )

    def test_build(self):
        with (
            patch.object(legal_nature, "fetch", return_value=make_pdf(PAGE)),
            patch.object(legal_nature, "SIZE", 2),
        ):
            table = legal_nature.build()["legal_nature"]

        self.assertEqual(table["1015"], "Órgão Público (X)")
        self.assertEqual(table["3271"], "Frente Plebiscitária ou Referendária")
        self.assertEqual(table["3123"], "Partido Político")
        self.assertEqual(list(table), sorted(table))

    def test_incomplete_table(self):
        with (
            patch.object(legal_nature, "fetch", return_value=make_pdf(PAGE)),
            self.assertRaisesRegex(ValueError, "2 legal natures"),
        ):
            legal_nature.build()


if __name__ == "__main__":
    main()
