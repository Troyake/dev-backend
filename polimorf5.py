from abc import ABC, abstractmethod

class Transporte(ABC):
    @abstractmethod
    def mover(self):
        pass

class Carro(Transporte):
    def mover(self):
        return f"O carro roda pelas estradas 😘."

class Aviao(Transporte):
    def mover(self):
        return f"O avião voa pelos céus 😎!"
    
class Barco(Transporte):
    def mover(self):
        return f"O barco navega pelos mares 🤩!"
    
def executar_movimento(objeto):
    print(objeto.mover())

Transportes = [Carro(), Aviao(), Barco()]

for i in Transportes:
    executar_movimento(i)