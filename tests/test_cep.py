from unittest import TestCase, main
from unittest.mock import MagicMock, patch

from brutils import get_state_by_cep
from brutils.cep import (
    CEPNotFound,
    InvalidCEP,
    format_cep,
    generate,
    get_address_from_cep,
    get_cep_information_from_address,
    is_valid,
    remove_symbols,
)
from brutils.ibge.uf import CEP_RANGES


class TestCEP(TestCase):
    def test_remove_symbols(self):
        self.assertEqual(remove_symbols("00000000"), "00000000")
        self.assertEqual(remove_symbols("01310-200"), "01310200")
        self.assertEqual(remove_symbols("01..310.-200.-"), "01310200")
        self.assertEqual(remove_symbols("abc01310200*!*&#"), "abc01310200*!*&#")
        self.assertEqual(
            remove_symbols("ab.c1.--.3-102.-0-.0-.*.-!*&#"), "abc1310200*!*&#"
        )
        self.assertEqual(remove_symbols("...---..."), "")

    def test_is_valid(self):
        # When CEP is not string, returns False
        self.assertIs(is_valid(1), False)

        # When CEP's len is different of 8, returns False
        self.assertIs(is_valid("1"), False)

        # When CEP does not contain only digits, returns False
        self.assertIs(is_valid("1234567-"), False)

        # When CEP is valid
        self.assertIs(is_valid("99999999"), True)
        self.assertIs(is_valid("88390000"), True)
        self.assertIs(is_valid("88390-000"), True)
        self.assertIs(is_valid(" 88.390/000 "), True)
        self.assertIs(is_valid(88390000), True)

        # A number has no zeros on the left
        self.assertIs(is_valid(1310200), False)

        for value in (None, True, 88390000.0, -88390000, "88390_000"):
            with self.subTest(value=value):
                self.assertIs(is_valid(value), False)

    def test_generate(self):
        for _ in range(10_000):
            self.assertIs(is_valid(generate()), True)

    def test_generate_belongs_to_a_state(self):
        for _ in range(1000):
            cep = generate()

            with self.subTest(cep=cep):
                self.assertIsNotNone(get_state_by_cep(cep))

    def test_generate_limits(self):
        total = sum(int(last) - int(first) + 1 for first, last, _ in CEP_RANGES)

        for position, expected in (
            (0, CEP_RANGES[0][0]),
            (total - 1, CEP_RANGES[-1][1]),
        ):
            with patch("brutils.cep.randrange", return_value=position) as mock:
                self.assertEqual(generate(), expected)
                mock.assert_called_once_with(total)


class TestFormatCEP(TestCase):
    def test_format_cep(self):
        self.assertEqual(format_cep("01310200"), "01310-200")
        self.assertEqual(format_cep("01310-200"), "01310-200")
        self.assertEqual(format_cep("013102009"), "01310-200")
        self.assertEqual(format_cep(20040020), "20040-020")

    def test_incomplete(self):
        self.assertEqual(format_cep("01310"), "01310")
        self.assertEqual(format_cep("013102"), "01310-2")

    def test_pad(self):
        self.assertEqual(format_cep(1310200), "13102-00")
        self.assertEqual(format_cep(1310200, pad=True), "01310-200")

    def test_nothing_to_format(self):
        for value in ("", "abc", None, -1):
            with self.subTest(value=value):
                self.assertEqual(format_cep(value, pad=True), "")


@patch("brutils.cep.urlopen")
class TestCEPAPICalls(TestCase):
    @patch("brutils.cep.loads")
    def test_get_address_from_cep_success(self, mock_loads, mock_urlopen):
        mock_loads.return_value = {"cep": "01310-200"}

        self.assertEqual(
            get_address_from_cep("01310200", True), {"cep": "01310-200"}
        )

    def test_get_address_from_cep_raise_exception_invalid_cep(
        self, mock_urlopen
    ):
        mock_data = MagicMock()
        mock_data.read.return_value = {"erro": True}
        mock_urlopen.return_value = mock_data

        self.assertIsNone(get_address_from_cep("013102009"))

    def test_get_address_from_cep_invalid_cep_raise_exception_invalid_cep(
        self, mock_urlopen
    ):
        with self.assertRaises(InvalidCEP):
            get_address_from_cep("abcdef", True)

    def test_get_address_from_cep_invalid_cep_raise_exception_cep_not_found(
        self, mock_urlopen
    ):
        mock_data = MagicMock()
        mock_data.read.return_value = {"erro": True}
        mock_urlopen.return_value = mock_data

        with self.assertRaises(CEPNotFound):
            get_address_from_cep("01310209", True)

    @patch("brutils.cep.loads")
    def test_get_cep_information_from_address_success(
        self, mock_loads, mock_urlopen
    ):
        mock_loads.return_value = [{"cep": "01310-200"}]

        self.assertDictEqual(
            get_cep_information_from_address(
                "SP", "Example", "Rua Example", True
            )[0],
            {"cep": "01310-200"},
        )

    @patch("brutils.cep.loads")
    def test_get_cep_information_from_address_success_with_uf_conversion(
        self, mock_loads, mock_urlopen
    ):
        mock_loads.return_value = [{"cep": "01310-200"}]

        self.assertDictEqual(
            get_cep_information_from_address(
                "São Paulo", "Example", "Rua Example", True
            )[0],
            {"cep": "01310-200"},
        )

    @patch("brutils.cep.loads")
    def test_get_cep_information_from_address_empty_response(
        self, mock_loads, mock_urlopen
    ):
        mock_loads.return_value = []

        self.assertIsNone(
            get_cep_information_from_address("SP", "Example", "Rua Example")
        )

    @patch("brutils.cep.loads")
    def test_get_cep_information_from_address_raise_exception_invalid_cep(
        self, mock_loads, mock_urlopen
    ):
        mock_loads.return_value = {"erro": True}

        self.assertIsNone(
            get_cep_information_from_address("SP", "Example", "Rua Example")
        )

    def test_get_cep_information_from_address_invalid_cep_dont_raise_exception_invalid_uf(
        self, mock_urlopen
    ):
        self.assertIsNone(
            get_cep_information_from_address("ABC", "Example", "Rua Example")
        )

    def test_get_cep_information_from_address_invalid_cep_raise_exception_invalid_uf(
        self, mock_urlopen
    ):
        with self.assertRaises(ValueError):
            get_cep_information_from_address(
                "ABC", "Example", "Rua Example", True
            )

    def test_get_cep_information_from_address_invalid_cep_raise_exception_cep_not_found(
        self, mock_urlopen
    ):
        mock_response = MagicMock()
        mock_response.read.return_value = {"erro": True}
        mock_urlopen.return_value = mock_response

        with self.assertRaises(CEPNotFound):
            get_cep_information_from_address(
                "SP", "Example", "Rua Example", True
            )


@patch("brutils.cep.urlopen")
class TestGetAddressFromCEP_MC_DC(TestCase):
    def test_ct1_cep_invalido_com_excecao(self, mock_urlopen):
        """CT1: cep inválido e raise_exceptions=True → lança InvalidCEP"""
        with self.assertRaises(InvalidCEP):
            get_address_from_cep("abcdefg", raise_exceptions=True)

    def test_ct2_cep_invalido_sem_excecao(self, mock_urlopen):
        """CT2: cep inválido e raise_exceptions=False → retorna None"""
        result = get_address_from_cep("abcdefg", raise_exceptions=False)
        self.assertIsNone(result)

    @patch("brutils.cep.loads")
    def test_ct3_cep_valido(self, mock_loads, mock_urlopen):
        """CT3: cep válido → retorna dicionário com endereço"""

        # A função get_address_from_cep faz dois loads() no mesmo JSON
        mock_loads.side_effect = [
            {"cep": "01001-000"},  # Primeiro loads para verificar "erro"
            {"cep": "01001-000"},  # Segundo loads para retornar Address
        ]

        # Simula a resposta da API ViaCEP
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"cep": "01001-000"}'

        # Corrige o mock para suportar o contexto "with urlopen(...) as f"
        mock_urlopen.return_value.__enter__.return_value = mock_response

        # Executa a chamada
        result = get_address_from_cep("01001000", raise_exceptions=False)

        # Valida o resultado
        self.assertIsInstance(result, dict)
        self.assertEqual(result.get("cep"), "01001-000")

    def test_ct4_erro_na_api_com_excecao(self, mock_urlopen):
        """CT4: cep válido mas inexistente + raise_exceptions=True → lança CEPNotFound"""
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"erro": true}'
        mock_urlopen.return_value = mock_response

        with self.assertRaises(CEPNotFound):
            get_address_from_cep("99999999", raise_exceptions=True)

    def test_ct5_erro_na_api_sem_excecao(self, mock_urlopen):
        """CT5: cep válido mas inexistente + raise_exceptions=False → retorna None"""
        mock_response = mock_urlopen.return_value
        mock_response.read.return_value = b'{"erro": true}'

        result = get_address_from_cep("99999999", raise_exceptions=False)
        self.assertIsNone(result)

    def test_ct6_viacep_responde_com_erro_e_raise_exceptions_true(
        self, mock_urlopen
    ):
        """
        CT6: cobre a linha 172 e a decisão CD2 (data.get("erro", True))
        """
        mock_response = MagicMock()
        mock_response.read.return_value = b'{"erro": true}'
        mock_urlopen.return_value = mock_response

        with self.assertRaises(CEPNotFound):
            get_address_from_cep("01001000", raise_exceptions=True)


if __name__ == "__main__":
    main()
