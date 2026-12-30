from decimal import Decimal
from unittest import TestCase, main

from brutils import (
    generate_pix_payload,
    get_pix_payload_info,
    is_valid_pix_payload,
)
from brutils.pix_payload import _read_fields

KEY = "123e4567-e12b-12d1-a456-426655440000"


class TestPixPayload(TestCase):
    def test_malformed_fields(self):
        for text in ("00AB01", "0", "0005abc", "0000", "0001a0001b"):
            self.assertIsNone(_read_fields(text))

    def test_malformed(self):
        for payload in ("", "0002", "00AB01", "000201X", "00990001", None):
            self.assertIs(is_valid_pix_payload(payload), False)
            self.assertIsNone(get_pix_payload_info(payload))

    def test_static_round_trip(self):
        payload = generate_pix_payload(
            "João da Silva",
            "São Paulo",
            key=KEY,
            amount=Decimal("10.50"),
            txid="PEDIDO123",
            description="Café",
        )

        self.assertIs(is_valid_pix_payload(payload), True)
        self.assertEqual(
            get_pix_payload_info(payload),
            {
                "merchant_name": "Joao da Silva",
                "merchant_city": "Sao Paulo",
                "point_of_initiation": "static",
                "key": KEY,
                "description": "Cafe",
                "amount": 10.5,
                "txid": "PEDIDO123",
            },
        )

    def test_dynamic_round_trip(self):
        payload = generate_pix_payload(
            "Loja", "Recife", url="pix.example.com/qr/v2/123"
        )
        info = get_pix_payload_info(payload)

        self.assertEqual(info["point_of_initiation"], "dynamic")
        self.assertEqual(info["url"], "pix.example.com/qr/v2/123")
        self.assertNotIn("key", info)

    def test_invalid_parameters(self):
        for kwargs in (
            {},
            {"key": "invalid"},
            {"key": KEY, "url": "pix.example.com/1"},
            {"url": "https://pix.example.com/1"},
            {"url": "pix.example.com/1", "amount": 1},
            {"key": KEY, "amount": 0},
            {"key": KEY, "amount": -1},
            {"key": KEY, "amount": 0.001},
            {"key": KEY, "amount": 1.999},
            {"key": KEY, "amount": float("inf")},
            {"key": KEY, "amount": float("nan")},
            {"key": KEY, "amount": 10**12},
            {"key": KEY, "amount": 10**400},
            {"key": KEY, "amount": Decimal("sNaN")},
            {"key": KEY, "amount": "10"},
            {"key": KEY, "txid": "a-b"},
        ):
            with self.subTest(kwargs=kwargs):
                self.assertIsNone(
                    generate_pix_payload("Loja", "Recife", **kwargs)
                )

    def test_binary_error_is_not_a_fraction_of_a_cent(self):
        payload = generate_pix_payload(
            "Loja", "Recife", key=KEY, amount=0.1 + 0.2
        )

        self.assertEqual(get_pix_payload_info(payload)["amount"], 0.3)

    def test_changed_payload(self):
        payload = generate_pix_payload("Loja", "Recife", key=KEY)

        self.assertIs(is_valid_pix_payload(payload.lower()), False)
        self.assertIs(
            is_valid_pix_payload(payload.replace("Loja", "Loji")), False
        )


if __name__ == "__main__":
    main()
