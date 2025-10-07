class Animal:
    def __init__(self, nome):
        self.nome = nome

    def emitir_som(self):
        print("Som genérico")

class Cachorro(Animal):
    def emitir_som(self):
        print ("Au au!")

class Gato(Animal):
    def emitir_som(self):
        print("Miar!")

dog = Cachorro("Rex")
cat = Gato("Tony")

dog.emitir_som()
cat.emitir_som()