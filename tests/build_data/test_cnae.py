from unittest import TestCase, main
from unittest.mock import patch

from scripts import cnae

JSON = """[
  {"id": "0111302", "descricao": "CULTIVO DE MILHO", "classe": {}},
  {"id": "0111301", "descricao": "CULTIVO DE ARROZ", "classe": {}},
  {"id": "01113", "descricao": "CEREAIS", "classe": {}}
]"""


class TestCnae(TestCase):
    def test_build(self):
        with (
            patch.object(cnae, "fetch", return_value=JSON.encode()),
            patch.object(cnae, "MINIMUM", 2),
        ):
            table = cnae.build()["cnae"]

        self.assertEqual(
            list(table.items()),
            [("0111301", "CULTIVO DE ARROZ"), ("0111302", "CULTIVO DE MILHO")],
        )


if __name__ == "__main__":
    main()
