from unittest import TestCase, main
from unittest.mock import patch

from brutils import get_municipalities, get_municipalities_by_area_code
from brutils.data.enums import UF
from brutils.ibge.municipality import (
    get_code_by_municipality_name,
    get_municipality_by_code,
)


class TestGetMunicipalityByCode(TestCase):
    def test_every_municipality(self):
        for municipality in get_municipalities():
            code = municipality["code"]

            with self.subTest(code=code):
                self.assertEqual(get_municipality_by_code(code), municipality)
                self.assertEqual(
                    get_municipality_by_code(int(code)), municipality
                )

    def test_symbols(self):
        self.assertEqual(
            get_municipality_by_code("355030-8"),
            {"code": "3550308", "name": "São Paulo", "state_code": "SP"},
        )

    def test_invalid(self):
        for code in ("", "355030", "9999999", None, 3550308.0, -3550308, True):
            with self.subTest(code=code):
                self.assertIsNone(get_municipality_by_code(code))

    def test_result_is_a_copy(self):
        get_municipality_by_code("3550308").clear()
        self.assertEqual(
            get_municipality_by_code("3550308")["name"], "São Paulo"
        )


class TestGetCodeByMunicipalityName(TestCase):
    def test_every_municipality(self):
        for municipality in get_municipalities():
            with self.subTest(municipality=municipality):
                self.assertEqual(
                    get_code_by_municipality_name(
                        municipality["name"], municipality["state_code"]
                    ),
                    municipality["code"],
                )

    def test_normalization(self):
        for name, uf, code in (
            ("Florianópolis", "sc", "4205407"),
            ("GOIANIA", " go ", "5208707"),
            ("conceicao  do\tCoite ", "Ba", "2908408"),
            ("Lauro Müller", "SC", "4209607"),
            ("aurora", "ce", "2301703"),
            ("aurora", "sc", "4201901"),
            ("Santa Bárbara d'Oeste", "SP", "3545803"),
            ("Santa Bárbara d’Oeste", "SP", "3545803"),
            ("santa barbara d‘oeste", "SP", "3545803"),
            ("Santa Bárbara d´Oeste", "SP", "3545803"),
            ("Santa Bárbara d`Oeste", "SP", "3545803"),
        ):
            with self.subTest(name=name, uf=uf):
                self.assertEqual(get_code_by_municipality_name(name, uf), code)

    def test_not_found(self):
        for name, uf in (
            ("Municipio Inexistente", "RS"),
            ("São Paulo", "RJ"),
            ("São Paulo", "XX"),
            ("São Paulo", ""),
            ("São Paulo", None),
            ("SaoPaulo", "SP"),
            ("", "SP"),
            (None, "SP"),
        ):
            with self.subTest(name=name, uf=uf):
                self.assertIsNone(get_code_by_municipality_name(name, uf))

        self.assertIsNone(get_code_by_municipality_name())
        self.assertIsNone(get_code_by_municipality_name("São Paulo"))

    def test_does_not_use_the_network(self):
        with patch("socket.socket", side_effect=AssertionError):
            self.assertIsNotNone(get_municipality_by_code("3550308"))
            self.assertIsNotNone(get_code_by_municipality_name("Bagé", "RS"))


class TestMunicipalities(TestCase):
    def test_invalid(self):
        for value in ("", "XX", "35", 35, ["SP"], None):
            self.assertEqual(get_municipalities(value), [])

        for value in ("", "0", "10", "abc", None):
            self.assertEqual(get_municipalities_by_area_code(value), [])

    def test_state_with_other_case(self):
        self.assertEqual(get_municipalities(" df "), get_municipalities("DF"))

    def test_get_municipalities(self):
        municipalities = get_municipalities()

        self.assertEqual(len(municipalities), 5571)
        self.assertEqual(
            sum(len(get_municipalities(uf)) for uf in UF.names), 5571
        )
        self.assertEqual(get_municipalities("XX"), [])


if __name__ == "__main__":
    main()
