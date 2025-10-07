class Veiculo:
    def __init__(self, marca, ano):
        self.marca = marca
        self.ano = ano

class Carro(Veiculo):
    def mostrar_tipo(self):
        print(f"Marca: {self.marca}\nAno: {self.ano}")

class Moto(Veiculo):
    def mostrar_tipo(self):
        print(f"Marca: {self.marca}\nAno: {self.ano}")

moto1 = Moto('Honda', 2025)
carro2 = Carro ('Volvo', 2026)

moto1.mostrar_tipo()
carro2.mostrar_tipo()