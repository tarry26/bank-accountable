import unittest
from bank_account import BankAcct


class TestBankAcct(unittest.TestCase):

    def setUp(self):
        self.bank = BankAcct(1000)

    def test_deposit(self):
        self.bank.deposit(200)
        self.assertEqual(self.bank.get_saldo(), 1200)

    def test_withdraw(self):
        self.bank.withdraw(300)
        self.assertEqual(self.bank.get_saldo(), 700)

    def test_withdraw_tidak_cukup(self):
        result = self.bank.withdraw(2000)
        self.assertEqual(result, "Saldo tidak mencukupi")


if __name__ == "__main__":
    unittest.main()