from abc import ABC, abstractmethod

class Forma(ABC):
    @abstractmethod
    def area(self):
        pass

class Retangulo(Forma):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

class Circulo(Forma):
    def __init__(self, raio):
        self.raio = raio


    def area(self):
        return 3.14 * (self.raio ** 2)


a1 = Retangulo(base=10, altura=5)
print("Área do Retângulo:", a1.area())

c1 = Circulo(raio=3)
print("Área do Círculo:", c1.area())
