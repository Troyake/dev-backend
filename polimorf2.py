from abc import ABC, abstractmethod

class Funcionario:
    @abstractmethod
    def calcular_pagamento(self):
        pass


class Assalariado(Funcionario):
    def __init__(self, salario_fixo):
        self.salario_fixo = salario_fixo

    def calcular_pagamento(self):
        return self.salario_fixo


class Horista(Funcionario):
    def __init__(self, valor_hora, horas_trabalhadas):
        self.valor_hora = valor_hora
        self.horas_trabalhadas = horas_trabalhadas

    def calcular_pagamento(self):
        return self.valor_hora * self.horas_trabalhadas


funcionarios = [
    Assalariado(90000),
    Horista(500, 160)
]

for f in funcionarios:
    print(f"Você receberá R$ {f.calcular_pagamento()}")
        
    
