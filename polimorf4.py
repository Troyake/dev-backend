from abc import ABC, abstractmethod

class Veiculo:
    @abstractmethod
    def abastecer(self):
        pass

class Carro(Veiculo):
    def abastecer(self):
        return f"O carro deve ser abastecer com gasolina 😘."

class Caminhao(Veiculo):
    def abastecer(self):
        return f"A Caminhao deve ser abastecido com diesel 😎!"

Veiculos = [Carro(), Caminhao()]

for i in Veiculos:
    print(i.abastecer())