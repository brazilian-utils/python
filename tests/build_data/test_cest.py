from datetime import date
from unittest import TestCase, main
from unittest.mock import patch

from scripts import cest

TODAY = date(2026, 1, 1)


def row(*cells, style="A9-1"):
    return (
        "<tr>"
        + "".join(f'<td><p class="{style}">{cell}</p></td>' for cell in cells)
        + "</tr>"
    )


def note(text):
    return f'<tr><td colspan="4"><p class="A8-1Remissao">{text}</p></td></tr>'


def page(goods="", segments=""):
    """Return a page with a good in each segment."""
    html = (
        '<p class="A6-1Subtitulo">ANEXO I</p>'
        + row("ITEM", "NOME DO SEGMENTO", "CÓDIGO DO SEGMENTO")
        + "".join(row(n, f"Segmento {n}", f"{n:02}") for n in range(1, 26))
        + segments
    )

    for number, annex in enumerate(cest.ANNEXES[1:], start=1):
        html += (
            f'<p class="A6-1Subtitulo">ANEXO {annex}</p>'
            + row("ITEM", "CEST", "NCM/SH", "DESCRIÇÃO")
            + row("1.0", f"{number:02}.001.00", "38", f"Item {number};")
            + (goods if number == 1 else "")
        )

    return html


class TestCest(TestCase):
    def test_build(self):
        html = page(
            note("Nova redação, efeitos a partir de 01.02.25")
            + row("2.0", "01.002.00", "39", "Tubos &amp; milho verde.")
            + note("Redação anterior, efeitos 01.06.21. a 31.08.24")
            + row("2.0", "01.002.00", "39", "Antiga")
            + row("2.0", "01.002.00", "39", "Antiga", style="A9-1verde")
            + note("Revogado")
            + row("3.0", "01.003.00", "", "REVOGADO")
            + row("4.0", "01.004.00", "40", "Com célula vazia", "")
        )
        # The annexes after the XXVI repeat goods of the others
        html += '<p class="A6-1Subtitulo">ANEXO XXVII</p>' + row(
            "1.0", "01.001.00", "38", "Item 1"
        )

        with (
            patch.object(cest, "fetch", return_value=html.encode()),
            patch.object(cest, "MINIMUM", 27),
        ):
            files = cest.build()

        self.assertEqual(files["cest"]["0100200"], "Tubos & milho verde")
        self.assertEqual(files["cest"]["0100100"], "Item 1")
        self.assertEqual(len(files["cest"]), 27)
        self.assertEqual(files["cest_segments"]["25"], "Segmento 25")

    def test_invalid_pages(self):
        for html, message in (
            ("<html>", "unexpected annexes"),
            (page(row("2.0", "01.001.00", "", "Outra")), "repeated"),
            (page(row("2.0", "02.002.00", "", "Outra")), "one segment"),
            (page(row("2.0", "01.002.00", "", "Outra", "x")), "more cells"),
            (page(segments=row("26", "Outro", "01")), "repeated"),
            (
                page()
                .replace('<p class="A9-1">25</p>', "", 1)
                .replace(
                    'Segmento 25</p></td><td><p class="A9-1">25', "Segmento 25"
                ),
                "unknown segments",
            ),
            (page(note("efeitos a partir de 1º.01.27")), "review"),
            (page().replace("02.001.00", "01.001.00"), "repeats codes"),
        ):
            with (
                self.subTest(message=message),
                self.assertRaisesRegex(ValueError, message),
            ):
                cest.parse_cest(html, TODAY)

        # In force from today on
        cest.parse_cest(page(note("efeitos a partir de 1º.01.26")), TODAY)


if __name__ == "__main__":
    main()
