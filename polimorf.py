from abc import ABC, abstractmethod

class Instrumento:
    @abstractmethod
    def tocar(self):
        pass

class Violao(Instrumento):
    def tocar(self):
        return f"O violão toca com as cordas!"

class Bateria(Instrumento):
    def tocar(self):
        return f"A bateria se toca com as baquetas!"

instrumentos = [Violao(), Bateria()]

for i in instrumentos:
    print(i.tocar())