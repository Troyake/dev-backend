class Funcionario:
    def trabalhar (self):
        print("O funcionario está trabalhando.")

class Estagiario(Funcionario):
    def trabalhar(self):
        print("O estagiário fez merda!")

f1 = Funcionario()
e1 = Estagiario()

f1.trabalhar()
e1.trabalhar()
