from io import BytesIO
from json import dumps
from threading import Event
from unittest import TestCase, main
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from brutils import get_address_info_by_cep, get_cep_info_by_address
from brutils.exceptions import CEPNotFound, CEPServiceError, InvalidCEP

VIACEP = {
    "cep": "01310-100",
    "logradouro": "Avenida Paulista",
    "bairro": "Bela Vista",
    "localidade": "São Paulo",
    "uf": "SP",
}
WIDENET = {
    "status": 200,
    "ok": True,
    "code": "01310-100",
    "state": "SP",
    "city": "São Paulo",
    "district": "Bela Vista",
    "address": "Avenida Paulista",
}
BRASILAPI = {
    "cep": "01310100",
    "state": "SP",
    "city": "São Paulo",
    "neighborhood": "Bela Vista",
    "street": "Avenida Paulista",
}
ADDRESS = BRASILAPI


def http_error(code):
    return HTTPError("https://example.com", code, "error", {}, None)


class LookupTestCase(TestCase):
    def setUp(self):
        """Replace the network: each host has an answer, or a list of them."""
        self.answers = {}
        self.urls = []

        for target, new in (
            ("brutils.cep.urlopen", self._urlopen),
            ("brutils.cep.RETRY_DELAY", 0),
        ):
            patcher = patch(target, new)
            patcher.start()
            self.addCleanup(patcher.stop)

    def _urlopen(self, request, timeout=None):
        self.urls.append(request.full_url)
        answer = self.answers[request.host.split(".")[-3]]

        if isinstance(answer, list):
            answer = answer.pop(0)

        if callable(answer):
            answer = answer()

        if isinstance(answer, Exception):
            raise answer

        return BytesIO(dumps(answer).encode())


class TestGetAddressInfoByCep(LookupTestCase):
    def test_providers(self):
        self.answers = {
            "viacep": VIACEP,
            "widenet": WIDENET,
            "brasilapi": BRASILAPI,
        }

        for provider in self.answers:
            with self.subTest(provider=provider):
                self.assertEqual(
                    get_address_info_by_cep("01310-100", [provider]), ADDRESS
                )

    def test_default_providers(self):
        self.answers = {"viacep": http_error(500), "brasilapi": BRASILAPI}

        self.assertEqual(get_address_info_by_cep("CEP 01310-100"), ADDRESS)
        self.assertCountEqual(
            self.urls,
            [
                "https://viacep.com.br/ws/01310100/json/",
                "https://brasilapi.com.br/api/cep/v1/01310100",
            ],
        )

    def test_first_answer_wins(self):
        release = Event()
        self.addCleanup(release.set)

        def wait():
            release.wait(10)
            return VIACEP

        self.answers = {"viacep": wait, "brasilapi": BRASILAPI}

        self.assertEqual(get_address_info_by_cep("01310100"), ADDRESS)
        self.assertIs(release.is_set(), False)

    def test_timeout(self):
        release = Event()
        self.addCleanup(release.set)
        self.answers = {"viacep": lambda: release.wait(10) and VIACEP}

        with self.assertRaises(CEPServiceError):
            get_address_info_by_cep("01310100", ["viacep"], timeout_ms=20)

    def test_timeout_not_reached(self):
        self.answers = {"viacep": VIACEP}
        self.assertEqual(
            get_address_info_by_cep("01310100", ["viacep"], timeout_ms=5000),
            ADDRESS,
        )

    def test_number(self):
        self.answers = {"viacep": VIACEP}
        self.assertEqual(get_address_info_by_cep(1310100, ["viacep"]), ADDRESS)

    def test_invalid_cep(self):
        for cep in ("", "0131010", "013101000", 123, 999999, -1310100, None):
            with self.subTest(cep=cep), self.assertRaises(InvalidCEP):
                get_address_info_by_cep(cep)

        self.assertEqual(self.urls, [])

    def test_invalid_options(self):
        for options in (
            {"providers": []},
            {"providers": ["correios"]},
            {"timeout_ms": 0},
            {"timeout_ms": -1},
            {"timeout_ms": float("nan")},
            {"timeout_ms": float("inf")},
        ):
            with self.subTest(options=options), self.assertRaises(ValueError):
                get_address_info_by_cep("01310100", **options)

    def test_not_found(self):
        cases = (
            {"viacep": {"erro": "true"}},
            {"widenet": {"status": 404, "ok": False}},
            {"brasilapi": http_error(404)},
            {"brasilapi": {"errors": [{}]}},
            {"viacep": {"erro": True}, "brasilapi": http_error(500)},
            # The answer is about another CEP or another state
            {"viacep": {**VIACEP, "cep": "01310-200"}},
            {"viacep": {**VIACEP, "uf": "RJ"}},
            {"viacep": {**VIACEP, "cep": None}},
        )

        for answers in cases:
            self.answers = answers

            with self.subTest(answers=answers), self.assertRaises(CEPNotFound):
                get_address_info_by_cep("01310100", list(answers))

    def test_service_error(self):
        cases = (
            {"viacep": http_error(500)},
            {"viacep": URLError("no network")},
            {"viacep": ["not an object"]},
            # A 404 of BrasilAPI can also be a failure
            {"viacep": http_error(500), "brasilapi": http_error(404)},
        )

        for answers in cases:
            self.answers = answers

            with (
                self.subTest(answers=answers),
                self.assertRaises(CEPServiceError),
            ):
                get_address_info_by_cep("01310100", list(answers))

    def test_retries(self):
        self.answers = {"viacep": [URLError("1"), TimeoutError("2"), VIACEP]}
        self.assertEqual(
            get_address_info_by_cep("01310100", ["viacep"]), ADDRESS
        )
        self.assertEqual(len(self.urls), 3)

    def test_missing_fields(self):
        self.answers = {"viacep": {"cep": "01310-100", "uf": "SP"}}
        self.assertEqual(
            get_address_info_by_cep("01310100", ["viacep"]),
            {
                "cep": "01310100",
                "state": "SP",
                "city": "",
                "neighborhood": "",
                "street": "",
            },
        )


class TestGetCepInfoByAddress(LookupTestCase):
    def test_success(self):
        self.answers = {"viacep": [[VIACEP]]}
        self.assertEqual(
            get_cep_info_by_address(" sp ", " São Paulo ", "Av. a/b?"), [VIACEP]
        )
        self.assertEqual(
            self.urls,
            ["https://viacep.com.br/ws/SP/Sao%20Paulo/Av.%20a%2Fb%3F/json/"],
        )

    def test_invalid(self):
        for args in (
            (),
            ("XX", "São Paulo", "Paulista"),
            (None, "São Paulo", "Paulista"),
            ("SP", "", "Paulista"),
            ("SP", "São Paulo", " Pa "),
            ("SP", None, "Paulista"),
            ("SP", "São Paulo"),
        ):
            with self.subTest(args=args), self.assertRaises(ValueError):
                get_cep_info_by_address(*args)

        self.assertEqual(self.urls, [])

    def test_not_found(self):
        for answer in ([], {"erro": True}):
            self.answers = {"viacep": [answer]}

            with self.subTest(answer=answer), self.assertRaises(CEPNotFound):
                get_cep_info_by_address("SP", "São Paulo", "Paulista")

    def test_errors(self):
        for answer, error in (
            (http_error(400), CEPServiceError),
            (URLError("no network"), URLError),
        ):
            self.answers = {"viacep": answer}

            with self.subTest(answer=answer), self.assertRaises(error):
                get_cep_info_by_address("SP", "São Paulo", "Paulista")


if __name__ == "__main__":
    main()
