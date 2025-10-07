class ContaBancaria:
    def __init__(self, saldo):
        self.__saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor
            print("Deposito efetuado com sucesso!")
        else:
            print("Valor do deposito precisa ser positivo.")

    def sacar(self, saque):
        if saque <= self.__saldo:
            self.__saldo -= saque
            print("Saque realizado com sucesso!")
        else:
            print("Saldo insuficiente!")

    def get_saldo(self):
        return self.__saldo

#valor = int(input("Digite um valor para depositar: "))
#sacar = int(input("Digite um valor para sacar: "))

conta = ContaBancaria(100)
conta.depositar(valor = int(input("Digite um valor para depositar: ")))
conta.sacar(saque = int(input("Digite um valor para sacar: ")))
print("Saldo final:", conta.get_saldo())
