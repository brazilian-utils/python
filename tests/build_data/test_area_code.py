from io import BytesIO
from unittest import TestCase, main
from unittest.mock import patch
from zipfile import ZipFile

from scripts import area_code

HEADER = (
    "CO_MUNICIPIO;SG_UF;NO_UF;NO_MUNICIPIO;CN;DT_INICIO_VIGENCIA;"
    "DT_FIM_VIGENCIA;DE_ALTERACAO_REGULAMENTAR;VIGENTE\r\n"
)
CSV = HEADER + (
    '5200050;GO;Goiás;"Abadia de Goiás";61;01/01/2000;;;Sim\r\n'
    '5200050;GO;Goiás;"Abadia de Goiás";62;01/01/1990;01/01/2000;;Não\r\n'
    '5200100;GO;Goiás;"D\'Oeste; x";61;01/01/2000;;;Sim\r\n'
    "5300108;DF;Distrito Federal;Brasília;61;01/01/2000;;;Sim\r\n"
    "4204202;SC;Santa Catarina;Chapecó;49;01/01/2000;;;Sim\r\n"
    "4205407;SC;Santa Catarina;Florianópolis;49;01/01/2000;;;Sim\r\n"
    "4100103;PR;Paraná;Abatiá;49;01/01/2000;;;Sim\r\n"
)


class TestAreaCode(TestCase):
    def test_build(self):
        content = BytesIO()

        with ZipFile(content, "w") as archive:
            archive.writestr(f"pgcn/{area_code.FILE}", CSV.encode("utf-8-sig"))

        with (
            patch.object(area_code, "fetch", return_value=content.getvalue()),
            patch.object(area_code, "SIZE", 2),
            patch.object(area_code, "MINIMUM_MUNICIPALITIES", 6),
        ):
            states = area_code.build()["area_codes"]

        self.assertEqual(
            list(states.items()), [("49", ["SC", "PR"]), ("61", ["DF", "GO"])]
        )

    def test_changed_archive(self):
        content = BytesIO()
        ZipFile(content, "w").close()

        with (
            patch.object(area_code, "fetch", return_value=content.getvalue()),
            self.assertRaisesRegex(ValueError, "has no Codigos_Nacionais"),
        ):
            area_code.build()

    def test_unexpected_rows(self):
        for row in (
            "520005;GO;;;61;;;;Sim",
            "5200050;XX;;;61;;;;Sim",
            "5200050;SP;;;61;;;;Sim",
            "5200050;GO;;;60;;;;Sim",
            "5200050;GO;;;61;;;;Sim\r\n5200050;GO;;;62;;;;Sim",
        ):
            with (
                self.subTest(row=row),
                self.assertRaisesRegex(ValueError, "unexpected row"),
            ):
                area_code.parse_area_codes(HEADER + row)


if __name__ == "__main__":
    main()
