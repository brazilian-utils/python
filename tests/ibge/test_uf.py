from unittest import TestCase
from zoneinfo import available_timezones

from brutils import (
    get_municipalities,
    get_regions,
    get_state_by_cep,
    get_state_by_ibge_code,
    get_state_capital,
    get_state_code_by_name,
    get_state_name_by_code,
    get_states,
    get_states_by_region,
    get_timezone_by_state,
)
from brutils.data.enums import UF, UF_CODE
from brutils.ibge.uf import (
    convert_code_to_uf,
    convert_name_to_uf,
    convert_uf_to_name,
)


class TestUF(TestCase):
    def test_convert_code_to_uf_valid(self):
        test_cases = [
            ("12", "AC"),
            ("27", "AL"),
            ("16", "AP"),
            ("13", "AM"),
            ("29", "BA"),
            ("23", "CE"),
            ("53", "DF"),
            ("32", "ES"),
            ("52", "GO"),
            ("21", "MA"),
            ("51", "MT"),
            ("50", "MS"),
            ("31", "MG"),
            ("15", "PA"),
            ("25", "PB"),
            ("41", "PR"),
            ("26", "PE"),
            ("22", "PI"),
            ("33", "RJ"),
            ("24", "RN"),
            ("43", "RS"),
            ("11", "RO"),
            ("14", "RR"),
            ("42", "SC"),
            ("35", "SP"),
            ("28", "SE"),
            ("17", "TO"),
        ]
        for code, expected_uf in test_cases:
            with self.subTest(code=code):
                self.assertEqual(convert_code_to_uf(code), expected_uf)

    def test_convert_code_to_uf_invalid(self):
        invalid_codes = ["99", "00", "", "AB", "1", "123"]
        for invalid_code in invalid_codes:
            with self.subTest(code=invalid_code):
                self.assertIsNone(convert_code_to_uf(invalid_code))

    def test_convert_uf_to_name_valid(self):
        test_cases = [
            ("SP", "São Paulo"),
            ("RJ", "Rio de Janeiro"),
            ("MG", "Minas Gerais"),
            ("DF", "Distrito Federal"),
            ("BA", "Bahia"),
            ("RS", "Rio Grande do Sul"),
        ]
        for uf, expected_name in test_cases:
            with self.subTest(uf=uf):
                self.assertEqual(convert_uf_to_name(uf), expected_name)

    def test_convert_uf_to_name_case_insensitive(self):
        test_cases = [
            ("sp", "São Paulo"),
            ("df", "Distrito Federal"),
            ("Rj", "Rio de Janeiro"),
        ]
        for uf, expected_name in test_cases:
            with self.subTest(uf=uf):
                self.assertEqual(convert_uf_to_name(uf), expected_name)

    def test_convert_uf_to_name_invalid(self):
        invalid_ufs = ["XX", "XXX", "", "A", "123", "  "]
        for invalid_uf in invalid_ufs:
            with self.subTest(uf=invalid_uf):
                self.assertIsNone(convert_uf_to_name(invalid_uf))

    def test_convert_name_to_uf_all_states(self):
        test_cases = [
            ("Acre", "AC"),
            ("Alagoas", "AL"),
            ("Amapá", "AP"),
            ("Amazonas", "AM"),
            ("Bahia", "BA"),
            ("Ceará", "CE"),
            ("Distrito Federal", "DF"),
            ("Espírito Santo", "ES"),
            ("Goiás", "GO"),
            ("Maranhão", "MA"),
            ("Mato Grosso", "MT"),
            ("Mato Grosso do Sul", "MS"),
            ("Minas Gerais", "MG"),
            ("Pará", "PA"),
            ("Paraíba", "PB"),
            ("Paraná", "PR"),
            ("Pernambuco", "PE"),
            ("Piauí", "PI"),
            ("Rio de Janeiro", "RJ"),
            ("Rio Grande do Norte", "RN"),
            ("Rio Grande do Sul", "RS"),
            ("Rondônia", "RO"),
            ("Roraima", "RR"),
            ("Santa Catarina", "SC"),
            ("São Paulo", "SP"),
            ("Sergipe", "SE"),
            ("Tocantins", "TO"),
        ]
        for state_name, expected_uf in test_cases:
            with self.subTest(state_name=state_name):
                self.assertEqual(convert_name_to_uf(state_name), expected_uf)

    def test_convert_name_to_uf_normalization(self):
        test_cases = [
            ("sao paulo", "SP"),
            ("SAO PAULO", "SP"),
            ("SãO pAuLo", "SP"),
            ("  Rio de Janeiro  ", "RJ"),
            ("ceara", "CE"),
            ("PARANÁ", "PR"),
            ("parana", "PR"),
        ]
        for state_name, expected_uf in test_cases:
            with self.subTest(state_name=state_name):
                self.assertEqual(convert_name_to_uf(state_name), expected_uf)

    def test_convert_name_to_uf_wrong_spacing(self):
        test_cases = [
            ("Sao  Paulo", "SP"),
            ("Rio  de  Janeiro", "RJ"),
            ("Mato   Grosso", "MT"),
            ("Rio   Grande   do   Sul", "RS"),
            ("Mato  Grosso  do  Sul", "MS"),
            ("Espírito  Santo", "ES"),
            ("Rio Grande  do Norte", "RN"),
        ]
        for state_name, expected_uf in test_cases:
            with self.subTest(state_name=state_name):
                self.assertEqual(convert_name_to_uf(state_name), expected_uf)

    def test_convert_name_to_uf_invalid_input(self):
        invalid_inputs = [
            None,
            "",
            "   ",
            "Estado Inválido",
            "São Pauloo",
            "Rio",
            "Brasil",
            "XYZ",
            123,
            [],
            {},
        ]
        for invalid_input in invalid_inputs:
            with self.subTest(input=repr(invalid_input)):
                self.assertIsNone(convert_name_to_uf(invalid_input))


class TestStates(TestCase):
    def test_not_strings(self):
        for value in (None, 35, ["SP"]):
            self.assertIsNone(get_timezone_by_state(value))
            self.assertIsNone(get_state_capital(value))
            self.assertEqual(get_states_by_region(value), [])

    def test_get_state_by_ibge_code(self):
        self.assertEqual(get_state_by_ibge_code("035")["code"], "SP")

        # Python refuses to convert so many digits to an integer
        for value in ("", "0", "1" * 5000):
            self.assertIsNone(get_state_by_ibge_code(value))

    def test_get_states(self):
        states = get_states()

        self.assertCountEqual([state["code"] for state in states], UF.names)

        for state in states:
            self.assertEqual(
                str(state["ibge_code"]), UF_CODE[state["code"]].value
            )
            self.assertEqual(get_state_by_ibge_code(state["ibge_code"]), state)

    def test_regions(self):
        by_region = [
            state
            for region in get_regions()
            for state in get_states_by_region(region["code"])
        ]

        self.assertEqual(len(get_regions()), 5)
        self.assertCountEqual(by_region, get_states())

    def test_capitals_are_municipalities(self):
        for uf in UF.names:
            self.assertIn(get_state_capital(uf), get_municipalities(uf))

    def test_timezones(self):
        timezones = available_timezones()

        for uf in UF.names:
            self.assertIsNotNone(get_timezone_by_state(uf))

            # Windows may not have the time zone database.
            if timezones:
                self.assertIn(get_timezone_by_state(uf), timezones)

    def test_get_state_by_cep(self):
        self.assertEqual(get_state_by_cep("72800-000")["code"], "GO")
        self.assertEqual(get_state_by_cep("73000-000")["code"], "DF")
        self.assertIsNone(get_state_by_cep("00000-000"))
        self.assertIsNone(get_state_by_cep("123"))

    def test_code_and_name(self):
        for state in get_states():
            with self.subTest(state=state["code"]):
                self.assertEqual(
                    get_state_name_by_code(f" {state['code'].lower()} "),
                    state["name"],
                )
                self.assertEqual(
                    get_state_code_by_name(f"\t{state['name'].upper()} "),
                    state["code"],
                )

    def test_code_and_name_not_found(self):
        for value in (None, 35, "", "XX", "S P"):
            with self.subTest(value=value):
                self.assertIsNone(get_state_name_by_code(value))
                self.assertIsNone(get_state_code_by_name(value))
