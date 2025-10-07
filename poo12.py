class Animal:
    def respirar(self):
        print("O animal está respirando!")

class Mamifero(Animal):
    def amamentar(self):
        print("O mamífero mama!")

class Cachorro(Mamifero):
    def latir(self):
        print("O cachorro late: au au!")

dog = Cachorro()

dog.respirar()
dog.amamentar()
dog.latir()
