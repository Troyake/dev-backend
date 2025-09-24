# criando e usando objetos com classe

# class pessoa:
#     def __init__(self, nome, idade):
#         self.nome = nome
#         self.idade = idade

#     def apresentar(self):
#         print(f"Olá, meu nome é {self.nome} e eu tenho {self.idade} anos")

#     def aniversario(self):
#         self.idade += 1
#         print(f"Parabens {self.nome}, você fez aniversário! Feliz {self.idade+1} anos")


# p1 = pessoa("Lana del Rey", 35)
# p2 = pessoa("Halsey", 31)

# p1.apresentar()
# p2.apresentar()
# p2.aniversario()
# p2.apresentar()

# Conta bancária
#Crie uma classe chamada ContaBancaria com os seguintes atributos: titular e saldo
# E os seguintes metodos: depositar(valor) - adiciona o valor ao saldo, sacar valor - subtrai o valor do saldo somente se houver saldo suficiente caso contrario exibe uma mensagem de erro, mostrar_saldo() que imprime o saldo atual da conta

class ContaBancaria:
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f'Depósito de R${valor:.2f} realizado com sucesso.')
        else:
            print('O valor do depósito deve ser positivo.')

    def sacar(self, valor):
        if valor <= 0:
            print('O valor do saque deve ser positivo.')
        elif valor <= self.saldo:
            self.saldo -= valor
            print(f'Saque de R${valor:.2f} realizado com sucesso.')
        else:
            print('Saldo insuficiente para realizar o saque.')

    def mostrar_saldo(self):
        print(f'Saldo atual de {self.titular}: R${self.saldo:.2f}')


conta = ContaBancaria('Marcos', 0.0)
conta.mostrar_saldo()
conta.depositar(500)
conta.sacar(200)
conta.sacar(400) 
conta.mostrar_saldo()


