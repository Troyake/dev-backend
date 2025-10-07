class Contabancaria:
    def __init__(self, titular, saldo):
        self.__titular = titular
        self.__saldo = saldo

    # Getter
    def get_saldo(self):
        return self.__saldo
    
    def get_titular(self):
        return self.__titular

    # Setter
    def depositar(self, valor):
        self.__saldo += valor

conta = Contabancaria("Ani", 1000)
print(conta.get_saldo())
conta.depositar(500)
print(conta.get_saldo())
print(conta.get_titular())