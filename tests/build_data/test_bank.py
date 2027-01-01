from unittest import TestCase, main
from unittest.mock import patch

from scripts import bank

CSV = (
    "ISPB,Nome_Reduzido,Número_Código,Participa_da_Compe,Acesso_Principal,"
    "Nome_Extenso,Início_da_Operação\r\n"
    '00360305,CAIXA,104,Sim,RSFN,"CAIXA, ECONOMICA ",22/04/2002\r\n'
    "00000000,BB,1,Sim,RSFN,Banco do Brasil S.A.,22/04/2002\r\n"
    "00038121,SELIC,n/a,Não,RSFN,Sem código,22/04/2002\r\n"
    "\r\n"
)


class TestBank(TestCase):
    def test_build(self):
        with (
            patch.object(bank, "fetch", return_value=CSV.encode("utf-8-sig")),
            patch.object(bank, "MINIMUM", 2),
        ):
            self.assertEqual(
                bank.build(),
                {
                    "banks": [
                        ["001", "00000000", "Banco do Brasil S.A."],
                        ["104", "00360305", "CAIXA, ECONOMICA"],
                    ]
                },
            )

    def test_changed_layout(self):
        for text in ("<html>\n", CSV.replace("00000000", "0")):
            with self.assertRaisesRegex(ValueError, "unexpected"):
                bank.parse_banks(text)


if __name__ == "__main__":
    main()
