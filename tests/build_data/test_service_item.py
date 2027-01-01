from unittest import TestCase, main
from unittest.mock import patch

from scripts import service_item

PAGE = b'<a href="/x/a&amp;b/ANEXO_B-nbs2-lista_servico_nacional-v1.xlsx">'
ROWS = [
    service_item.HEADER,
    ["", "1", "0", "0", "Informática"],
    ["", "1", "2", "0", "Programação  de\ncomputadores."],
    ["", "1", "1", "0", "Análise."],
    ["010101", "1", "1", "1", "Desdobro"],
    ["", "99", "1", "0", "Fora da lei"],
    ["note"],
]


class TestServiceItem(TestCase):
    def test_build(self):
        with (
            patch.object(
                service_item, "fetch", side_effect=[PAGE, b"xlsx"]
            ) as fetch,
            patch.object(
                service_item,
                "read_xlsx",
                return_value={service_item.SHEET: ROWS},
            ),
            patch.object(service_item, "MINIMUM", 2),
        ):
            table = service_item.build()["service_item"]

        self.assertEqual(
            list(table.items()),
            [("0101", "Análise."), ("0102", "Programação de computadores.")],
        )
        self.assertEqual(
            fetch.call_args.args[0],
            "https://www.gov.br/x/a&b/"
            "ANEXO_B-nbs2-lista_servico_nacional-v1.xlsx/@@download/file",
        )

    def test_link_in_json(self):
        self.assertEqual(
            service_item.find_workbook(
                r'"html":"\u003Ca href=\"https:\u002F\u002Fwww.gov.br\u002F'
                r'anexo-b-nbs2-lista-servico-nacional-v1.01.xlsx\" target="'
            ),
            "https://www.gov.br/anexo-b-nbs2-lista-servico-nacional-v1.01.xlsx",
        )

    def test_changed_layout(self):
        with self.assertRaisesRegex(ValueError, "no link"):
            service_item.find_workbook("<html>")

        with self.assertRaisesRegex(ValueError, "unexpected header"):
            service_item.parse_service_items(ROWS[1:])


if __name__ == "__main__":
    main()
