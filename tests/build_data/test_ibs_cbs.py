from datetime import date
from unittest import TestCase, main
from unittest.mock import patch

from scripts import ibs_cbs

# 46023 is 2026-01-01
SHEETS = {
    "CST": [
        ["CST-IBS/CBS", "Descrição CST-IBS/CBS"],
        ["200", "Alíquota  reduzida "],
        ["000", "Tributação integral"],
    ],
    "cClassTrib": [
        [
            "CST-IBS/CBS",
            "Descrição CST-IBS/CBS",
            "cClassTrib",
            "Nome cClassTrib",
            "Descrição cClassTrib",
            "dIniVig",
            "dFimVig",
        ],
        ["200", "Outra", "200002", "Nome 2", "Descrição 2", "46023", ""],
        ["000", "Outra", "000001", "Nome 1", "Descrição 1", "", "46023"],
        ["200", "Outra", "200003", "Fim", "Fim", "45000", "46022"],
        ["200", "Outra", "200004", "Início", "Início", "46024", ""],
    ],
    "Vazia": [],
}
PAGE = (
    '<a href="exibirArquivo.aspx?conteudo=old">Tabela de Código de '
    "Classificação Tributária do IBS/CBS - Publicada em 01/12/2025</a>"
    '<a href="exibirArquivo.aspx?conteudo=a b&amp;c="><span>Tabela de</span>'
    "<span>Classificação Tributária do IBS e CBS</span> Publicada em "
    '02/01/2026</a><a href="exibirArquivo.aspx?conteudo=x">Outro</a>'
)


class TestIbsCbs(TestCase):
    def test_parse(self):
        files = ibs_cbs.parse_ibs_cbs(SHEETS, date(2026, 1, 1))

        self.assertEqual(
            files,
            {
                "cst_ibs_cbs": {
                    "000": "Tributação integral",
                    "200": "Alíquota reduzida",
                },
                "class_trib": {
                    "000001": ["Nome 1", "Descrição 1"],
                    "200002": ["Nome 2", "Descrição 2"],
                },
            },
        )
        self.assertEqual(list(files["class_trib"]), ["000001", "200002"])

    def test_unexpected_codes(self):
        for cst, class_trib in (("20", "200001"), ("200", "300001")):
            sheets = {
                "CST": [SHEETS["CST"][0], [cst, "x"]],
                "cClassTrib": [
                    SHEETS["cClassTrib"][0],
                    [cst, "x", class_trib, "x", "x"],
                ],
            }

            with self.assertRaisesRegex(ValueError, "unexpected"):
                ibs_cbs.parse_ibs_cbs(sheets, date(2026, 1, 1))

    def test_build(self):
        with (
            patch.object(
                ibs_cbs, "fetch", side_effect=[PAGE.encode(), b"xlsx"]
            ) as fetch,
            patch.object(ibs_cbs, "read_xlsx", return_value=SHEETS),
            patch.object(ibs_cbs, "MINIMUM_CST", 2),
            patch.object(ibs_cbs, "MINIMUM_CLASS_TRIB", 1),
        ):
            self.assertEqual(
                list(ibs_cbs.build()), ["cst_ibs_cbs", "class_trib"]
            )

        self.assertEqual(
            fetch.call_args.args[0],
            f"{ibs_cbs.PORTAL_URL}exibirArquivo.aspx?conteudo=a+b&c=",
        )

    def test_page_without_table(self):
        with self.assertRaisesRegex(ValueError, "no table"):
            ibs_cbs.find_workbook("<html>")


if __name__ == "__main__":
    main()
