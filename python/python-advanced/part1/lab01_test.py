#  File name: lab01_test.py
#  Description: A possible test solution for the 'Classes, Instances, Attributes, Methods LAB' from Python Python Advanced: Object-Oriented Programming
#  Author: Ana Paula da Silva Souza
#  Date: 2026-12-13
#  Version: 1.0
#  License: Apache
#

import unittest
from lab01_mobilephone import MobilePhone

class TestMobilePhone(unittest.TestCase):
    def setUp(self):
        """Cria dois telefones novos antes de cada teste rodar."""
        self.phone1 = MobilePhone("16-91234-1234")
        self.phone2 = MobilePhone("11-94321-4321")

    def test_initial_numbers(self):
        """Verifica se o atributo de instância self.number é armazenado corretamente."""
        self.assertEqual(self.phone1.number, "16-91234-1234")
        self.assertEqual(self.phone2.number, "11-94321-4321")

    def test_turn_on(self):
        """Verifica a mensagem ao ligar cada aparelho."""
        self.assertEqual(
            self.phone1.turn_on(),
            "mobile phone 16-91234-1234 is turned on"
        )
        self.assertEqual(
            self.phone2.turn_on(),
            "mobile phone 11-94321-4321 is turned on"
        )

    def test_calling(self):
        """Verifica a mensagem ao realizar uma chamada."""
        self.assertEqual(self.phone1.call("22-99995-4343"), "calling 22-99995-4343")

    def test_turn_off(self):
        """Verifica a mensagem ao desligar os aparelhos."""
        self.assertEqual(self.phone1.turn_off(), "mobile phone is turned off")
        self.assertEqual(self.phone2.turn_off(), "mobile phone is turned off")

    def test_full_scenario_sequence(self):
        """Valida a sequência completa descrita no cenário do lab."""
        outcomes = [
            self.phone1.turn_on(),
            self.phone2.turn_on(),
            self.phone1.call("22-99995-4343"),
            self.phone1.turn_off(),
            self.phone2.turn_off(),
        ]
        expected = [
            "mobile phone 16-91234-1234 is turned on",
            "mobile phone 11-94321-4321 is turned on",
            "calling 22-99995-4343",
            "mobile phone is turned off",
            "mobile phone is turned off",
        ]
        self.assertEqual(outcomes, expected)


if __name__ == '__main__':
    unittest.main()
