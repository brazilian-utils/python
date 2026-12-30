from decimal import Decimal
from unittest import TestCase

from brutils import convert_currency_to_words, parse_currency
from brutils.currency import convert_real_to_text, format_currency


class TestFormatCurrency(TestCase):
    def test_when_value_is_a_decimal_value(self):
        assert format_currency(Decimal("123236.70")) == "R$ 123.236,70"

    def test_when_value_is_a_float_value(self):
        assert format_currency(123236.70) == "R$ 123.236,70"

    def test_when_value_is_negative(self):
        assert format_currency(-123236.70) == "R$ -123.236,70"

    def test_when_value_is_zero(self):
        assert format_currency(0) == "R$ 0,00"

    def test_when_negative_value_rounds_to_zero(self):
        for value in (-0.001, -0.004, -0.0, "-0.00", Decimal("-0.0049")):
            with self.subTest(value=value):
                assert format_currency(value) == "R$ 0,00"

        assert format_currency(-0.006) == "R$ -0,01"

    def test_when_value_is_negative_infinity(self):
        assert format_currency(float("-inf")) == "R$ -Infinity"

    def test_value_decimal_replace_rounding(self):
        assert format_currency(-123236.7676) == "R$ -123.236,77"

    def test_when_value_is_not_a_valid_currency(self):
        assert format_currency("not a number") is None
        assert format_currency("09809,87") is None
        assert format_currency("897L") is None


class TestConvertRealToText(TestCase):
    def test_convert_real_to_text(self):
        self.assertEqual(convert_real_to_text(0.00), "Zero reais")
        self.assertEqual(convert_real_to_text(0.01), "Um centavo")
        self.assertEqual(convert_real_to_text(0.50), "Cinquenta centavos")
        self.assertEqual(convert_real_to_text(1.00), "Um real")
        self.assertEqual(
            convert_real_to_text(-50.25),
            "Menos cinquenta reais e vinte e cinco centavos",
        )
        self.assertEqual(
            convert_real_to_text(1523.45),
            "Mil, quinhentos e vinte e três reais e quarenta e cinco centavos",
        )
        self.assertEqual(convert_real_to_text(1000000.00), "Um milhão de reais")
        self.assertEqual(
            convert_real_to_text(2000000.00), "Dois milhões de reais"
        )
        self.assertEqual(
            convert_real_to_text(1000000000.00), "Um bilhão de reais"
        )
        self.assertEqual(
            convert_real_to_text(2000000000.00), "Dois bilhões de reais"
        )
        self.assertEqual(
            convert_real_to_text(1000000000000.00), "Um trilhão de reais"
        )
        self.assertEqual(
            convert_real_to_text(2000000000000.00), "Dois trilhões de reais"
        )
        self.assertEqual(
            convert_real_to_text(1000000.45),
            "Um milhão de reais e quarenta e cinco centavos",
        )
        self.assertEqual(
            convert_real_to_text(2000000000.99),
            "Dois bilhões de reais e noventa e nove centavos",
        )
        self.assertEqual(
            convert_real_to_text(1234567890.50),
            "Um bilhão, duzentos e trinta e quatro milhões, quinhentos e sessenta e sete mil, oitocentos e noventa reais e cinquenta centavos",
        )

        # Almost zero values
        self.assertEqual(convert_real_to_text(0.001), "Zero reais")
        self.assertEqual(convert_real_to_text(0.009), "Zero reais")

        # Negative milions
        self.assertEqual(
            convert_real_to_text(-1000000.00), "Menos um milhão de reais"
        )
        self.assertEqual(
            convert_real_to_text(-2000000.50),
            "Menos dois milhões de reais e cinquenta centavos",
        )

        # billions with cents
        self.assertEqual(
            convert_real_to_text(1000000000.01),
            "Um bilhão de reais e um centavo",
        )
        self.assertEqual(
            convert_real_to_text(1000000000.99),
            "Um bilhão de reais e noventa e nove centavos",
        )

        self.assertEqual(
            convert_real_to_text(999999999999.99),
            "Novecentos e noventa e nove bilhões, novecentos e noventa e nove milhões, novecentos e noventa e nove mil, novecentos e noventa e nove reais e noventa e nove centavos",
        )

        # trillions with cents
        self.assertEqual(
            convert_real_to_text(1000000000000.01),
            "Um trilhão de reais e um centavo",
        )
        self.assertEqual(
            convert_real_to_text(1000000000000.99),
            "Um trilhão de reais e noventa e nove centavos",
        )
        self.assertEqual(
            convert_real_to_text(9999999999999.99),
            "Nove trilhões, novecentos e noventa e nove bilhões, novecentos e noventa e nove milhões, novecentos e noventa e nove mil, novecentos e noventa e nove reais e noventa e nove centavos",
        )

        # 1 quadrillion
        self.assertEqual(
            convert_real_to_text(1000000000000000.00),
            "Um quatrilhão de reais",
        )

        # Edge cases should return None
        self.assertIsNone(
            convert_real_to_text("invalid_value")
        )  # invalid value
        self.assertIsNone(convert_real_to_text(None))  # None value
        self.assertIsNone(
            convert_real_to_text(-1000000000000001.00)
        )  # less than -1 quadrillion
        self.assertIsNone(
            convert_real_to_text(-1000000000000001.00)
        )  # more than 1 quadrillion
        self.assertIsNone(convert_real_to_text(float("inf")))  # Infinity
        self.assertIsNone(
            convert_real_to_text(float("nan"))
        )  # Not a number (NaN)


class TestParseCurrency(TestCase):
    def test_invalid_precision(self):
        for precision in (
            None,
            "3",
            True,
            float("nan"),
            float("inf"),
            10**400,
        ):
            self.assertEqual(parse_currency("123456", precision), 1234.56)

    def test_precision(self):
        self.assertEqual(parse_currency("123456"), 1234.56)
        self.assertEqual(parse_currency("123456", precision=0), 123456.0)
        self.assertEqual(parse_currency("1.234"), 1234.0)
        self.assertEqual(parse_currency("1.234", precision=3), 1.234)
        self.assertEqual(parse_currency("1.234", precision=3.9), 1.234)

    def test_punctuation_at_the_end(self):
        for text, expected in (
            ("R$ 1.234,56.", 1234.56),
            ("R$ 10,00 (dez reais).", 10.0),
            ("R$ 10,00...", 10.0),
            ("1.234,", 1234.0),
            ("1234.", 1234.0),
            ("R$ .", 0.0),
        ):
            self.assertEqual(parse_currency(text), expected)

    def test_result_is_float(self):
        for value in ("", "abc", "-", "-0,00", "R$ 1.234,56", None):
            result = parse_currency(value)
            self.assertIsInstance(result, float)
            self.assertNotEqual(str(result), "-0.0")


class TestFormatCurrencyOptions(TestCase):
    def test_symbol(self):
        self.assertEqual(format_currency(1234.5, symbol=False), "1.234,50")
        self.assertEqual(format_currency(-1234.5, symbol=False), "-1.234,50")

    def test_precision(self):
        self.assertEqual(format_currency(1234.5678, precision=0), "R$ 1.235")
        self.assertEqual(format_currency(1234.5, precision=3), "R$ 1.234,500")
        self.assertEqual(format_currency(1, precision=-1), "R$ 1")
        self.assertEqual(format_currency(-0.4, precision=0), "R$ 0")


class TestConvertCurrencyToWords(TestCase):
    def test_values(self):
        cases = {
            0: "zero reais",
            0.001: "zero reais",
            -0.001: "zero reais",
            1: "um real",
            0.01: "um centavo",
            1.99: "um real e noventa e nove centavos",
            1.999: "um real e noventa e nove centavos",
            -2: "menos dois reais",
            1_000_000: "um milhão de reais",
            1_000_001: "um milhão e um reais",
            Decimal("2000000.50"): "dois milhões de reais e cinquenta centavos",
        }

        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(convert_currency_to_words(value), expected)

    def test_invalid(self):
        for value in (
            None,
            "",
            "1",
            True,
            float("nan"),
            float("inf"),
            Decimal("sNaN"),
            10**15,
            10**400,
        ):
            with self.subTest(value=value):
                self.assertEqual(convert_currency_to_words(value), "")

    def test_cents_beyond_float_precision(self):
        self.assertNotIn(
            "centavo", convert_currency_to_words(999_999_999_999_999.5)
        )
        self.assertIn(
            "cinquenta centavos",
            convert_currency_to_words(Decimal("999999999999999.5")),
        )
