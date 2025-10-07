class Aluno:
    def __init__(self, nome, nota):
        self.__nome = nome
        self.set_nota(nota)

    def get_nota(self):
        return self.__nota
    
    def get_nome(self):
        return self.__nome
    
    def set_nota(self, valor):
        if 0 <= valor <= 10:
            self.__nota = valor
        else:
            print("Dados inválidos!")

# Criando aluno
nota = Aluno("Otávio", 9)

# Mostrando nome
print(nota.get_nome())

# Tentando atualizar com nota inválida
nota.set_nota(12)
