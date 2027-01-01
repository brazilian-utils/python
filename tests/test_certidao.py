from unittest import TestCase, main

from brutils import (
    get_certidao_info,
    is_valid_certidao,
)


class TestCertidao(TestCase):
    def test_accept(self):
        certidao = "10453901552013100012021000012321"

        self.assertIs(is_valid_certidao(certidao, ["birth"]), True)
        self.assertIs(is_valid_certidao(certidao, ["death", "banns"]), False)
        self.assertIs(is_valid_certidao(certidao, []), False)

    def test_info_of_invalid(self):
        self.assertIsNone(get_certidao_info("1" * 32))


if __name__ == "__main__":
    main()
