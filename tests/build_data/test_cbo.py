from unittest import TestCase, main
from unittest.mock import patch

from brutils._internals import _load_data
from scripts import cbo


class TestCbo(TestCase):
    def test_data_file_is_up_to_date(self):
        table = cbo.build()["cbo"]

        self.assertEqual(table, _load_data("cbo"))
        self.assertEqual(list(table), list(_load_data("cbo")))

    def test_source_that_was_not_reviewed(self):
        with (
            patch.object(cbo, "SOURCE_SHA256", "0"),
            self.assertRaisesRegex(ValueError, "SHA-256"),
        ):
            cbo.build()

    def test_changed_header(self):
        with self.assertRaisesRegex(ValueError, "unexpected header"):
            cbo.parse_cbo("CODIGO,TITULO\n")


if __name__ == "__main__":
    main()
