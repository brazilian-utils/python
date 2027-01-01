import json
import ssl
from datetime import date
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError
from zipfile import ZipFile

from scripts._internals import (
    check_size,
    clean,
    dump,
    fetch,
    parse_date,
    read_xlsx,
    strip_tags,
    write_data,
)
from scripts.ibs_cbs import PORTAL_CA

URL = "https://example.com/table.csv"


def http_error(status):
    return HTTPError(URL, status, "", None, None)  # type: ignore[arg-type]


@patch("scripts._internals.time.sleep")
@patch("scripts._internals.urlopen")
class TestFetch(TestCase):
    def test_success(self, urlopen, sleep):
        urlopen.return_value.__enter__.return_value.read.return_value = b"ok"

        self.assertEqual(fetch(URL, {"Cookie": "a=1"}), b"ok")
        self.assertEqual(urlopen.call_args.args[0].get_header("Cookie"), "a=1")
        sleep.assert_not_called()

    def test_tries_again(self, urlopen, sleep):
        response = MagicMock()
        response.__enter__.return_value.read.return_value = b"ok"
        urlopen.side_effect = [http_error(503), URLError("reset"), response]

        self.assertEqual(fetch(URL), b"ok")
        self.assertEqual(sleep.call_count, 2)

    def test_gives_up(self, urlopen, sleep):
        for error, calls in ((http_error(503), 3), (http_error(404), 1)):
            urlopen.reset_mock()
            urlopen.side_effect = error

            with self.assertRaises(HTTPError):
                fetch(URL)

            self.assertEqual(urlopen.call_count, calls)

    def test_extra_ca(self, urlopen, sleep):
        def context(**options):
            fetch(URL, **options)

            return urlopen.call_args.kwargs["context"]

        default = context()
        extra = context(extra_ca=PORTAL_CA)

        # The certificate is only added: the connection is still verified
        for item in (default, extra):
            self.assertIs(item.verify_mode, ssl.CERT_REQUIRED)
            self.assertIs(item.check_hostname, True)

        self.assertIn("Root YR", str(extra.get_ca_certs()))


class TestTexts(TestCase):
    def test_clean(self):
        self.assertEqual(clean("  a\u00a0 b\r\n c "), "a b c")

    def test_strip_tags(self):
        self.assertEqual(
            strip_tags("<p>1&ordm; <!-- <b>x</b> -->a &amp;&nbsp;b</p>"),
            "1º a & b",
        )

    def test_parse_date(self):
        self.assertEqual(parse_date("31/12/9999"), date(9999, 12, 31))

        for text in ("31/02/2026", "2026-02-01", ""):
            with self.assertRaises(ValueError):
                parse_date(text)


class TestWriteData(TestCase):
    def test_dump(self):
        self.assertEqual(
            dump({"a": {"b": ["ç", 1]}, "c": 2}),
            '{\n  "a": {\n    "b": ["ç", 1]\n  },\n  "c": 2\n}',
        )
        self.assertEqual(dump(["1", ["2", 3]]), '[\n  "1",\n  ["2", 3]\n]')

    def test_write_data(self):
        with TemporaryDirectory() as folder:
            with patch("scripts._internals.DATA_DIR", Path(folder)):
                write_data("table", {"1": "Ação"})

                with self.assertRaises(ValueError):
                    write_data("empty", {})

            path = Path(folder) / "table.json"
            self.assertEqual(path.read_bytes()[-3:], b"\n}\n")
            self.assertEqual(
                json.loads(path.read_text(encoding="utf-8")), {"1": "Ação"}
            )
            self.assertEqual(list(Path(folder).iterdir()), [path])

    def test_check_size(self):
        check_size("table", ["1"], 1)

        with self.assertRaisesRegex(ValueError, "table: 1 entries"):
            check_size("table", ["1"], 2)


class TestReadXlsx(TestCase):
    MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    LINKS = (
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    )

    def _workbook(self, rows, strings=None):
        files = {
            "xl/workbook.xml": (
                f'<workbook xmlns="{self.MAIN}" xmlns:r="{self.LINKS}">'
                '<sheets><sheet name="A &amp; B" r:id="rId1"/></sheets>'
                "</workbook>"
            ),
            "xl/_rels/workbook.xml.rels": (
                '<Relationships><Relationship Id="rId1" '
                'Target="worksheets/sheet1.xml"/></Relationships>'
            ),
            "xl/worksheets/sheet1.xml": (
                f'<worksheet xmlns="{self.MAIN}"><sheetData>{rows}'
                "</sheetData></worksheet>"
            ),
        }

        if strings:
            files["xl/sharedStrings.xml"] = (
                f'<sst xmlns="{self.MAIN}">{strings}</sst>'
            )

        content = BytesIO()

        with ZipFile(content, "w") as workbook:
            for path, text in files.items():
                workbook.writestr(path, text)

        return content.getvalue()

    def test_cells(self):
        workbook = self._workbook(
            '<row r="1"><c r="A1" t="s"><v>1</v></c><c r="C1"><v>5</v></c></row>'
            '<row r="2"/>'
            '<row r="3"><c r="AA3" t="inlineStr"><is><t>x</t></is></c></row>',
            "<si><t>unused</t></si><si><r><t>Ser</t></r><r><t>viço</t></r>"
            "<rPh><t>phonetic</t></rPh></si>",
        )

        self.assertEqual(
            read_xlsx(workbook),
            {"A & B": [["Serviço", "", "5"], [""] * 26 + ["x"]]},
        )

    def test_without_shared_strings(self):
        workbook = self._workbook('<row r="1"><c r="B1"><v>1</v></c></row>')

        self.assertEqual(read_xlsx(workbook), {"A & B": [["", "1"]]})


if __name__ == "__main__":
    main()
