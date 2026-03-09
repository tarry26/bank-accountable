class BankAcct:

    def __init__(self, saldo=0):
        self.__saldo = saldo

    # setter
    def set_saldo(self, saldo):
        self.__saldo = saldo

    # getter
    def get_saldo(self):
        return self.__saldo

    def deposit(self, jumlah):
        self.__saldo += jumlah
        return self.__saldo

    def withdraw(self, jumlah):
        if jumlah > self.__saldo:
            return "Saldo tidak mencukupi"
        self.__saldo -= jumlah
        return self.__saldo