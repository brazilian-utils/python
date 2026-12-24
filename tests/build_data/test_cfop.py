from unittest import TestCase, main
from unittest.mock import patch

from scripts import cfop


def paragraph(text, style="A5-1TextoAcordo"):
    return f'<p class="{style}">{text}</p>\n'


HTML = "".join(
    (
        paragraph("1.100 - COMPRAS"),
        paragraph("Classificam-se neste grupo as compras"),
        paragraph("7.667 – Venda  de &amp; combustível."),
        paragraph("Classificam-se neste código as vendas"),
        paragraph("7.667 - Antiga", "A8-3RedacaoAnt"),
        paragraph("Classificam-se neste código as vendas", "A8-3RedacaoAnt"),
        paragraph("1.255 - Energia. Classificam-se neste código as compras"),
    )
)


class TestCfop(TestCase):
    def test_build(self):
        with (
            patch.object(cfop, "fetch", return_value=HTML.encode()),
            patch.object(cfop, "MINIMUM", 2),
        ):
            table = cfop.build()["cfop"]

        self.assertEqual(
            list(table.items()),
            [("1255", "Energia"), ("7667", "Venda de & combustível")],
        )

    def test_incomplete_table(self):
        with (
            patch.object(cfop, "fetch", return_value=b"<html>"),
            self.assertRaisesRegex(ValueError, "cfop: 0 entries"),
        ):
            cfop.build()


if __name__ == "__main__":
    main()
