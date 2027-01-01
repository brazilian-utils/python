from hashlib import sha256
from io import BytesIO
from unittest import TestCase, main
from unittest.mock import patch
from zipfile import ZipFile

from scripts import cid10


def make_archive(subcategories):
    content = BytesIO()

    with ZipFile(content, "w") as archive:
        archive.writestr(
            "CID-10-CATEGORIAS.CSV",
            "CAT;CLASSIF;DESCRICAO;\r\nB00;;Infecções;\r\nA00;;Cólera;\r\n\r\n".encode(
                "cp1252"
            ),
        )
        archive.writestr(
            "CID-10-SUBCATEGORIAS.CSV",
            f"SUBCAT;DESCRICAO;\r\n{subcategories}".encode("cp1252"),
        )

    return content.getvalue()


class TestCid10(TestCase):
    def test_build(self):
        archive = make_archive('A000;Dita "clássica";\r\nA0;x;\r\n')

        with (
            patch.object(cid10, "fetch", return_value=archive),
            patch.object(cid10, "SOURCE_SHA256", sha256(archive).hexdigest()),
            patch.object(cid10, "MINIMUM", 7),
        ):
            table = cid10.build()["cid10"]

        self.assertEqual(list(table), ["A00", "A000", "B00", *cid10.ADDITIONS])
        self.assertEqual(table["A000"], 'Dita "clássica"')

    def test_source_that_was_not_reviewed(self):
        with (
            patch.object(cid10, "fetch", return_value=b"other"),
            self.assertRaisesRegex(ValueError, "SHA-256"),
        ):
            cid10.build()

    def test_source_with_the_additions(self):
        with self.assertRaisesRegex(ValueError, "ADDITIONS"):
            cid10.parse_cid10(make_archive("U071;COVID-19;\r\n"))


if __name__ == "__main__":
    main()
