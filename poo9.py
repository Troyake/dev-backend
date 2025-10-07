class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

class Professor(Pessoa):
    def __init__(self, nome, idade, materia):
        super().__init__(nome, idade)
        self.materia = materia

user1 = Pessoa("Guilherme", 26)
user2 = Professor ("John", 38, "Física Quantica")

print("Nome:", user1.nome, "\nIdade:", user1.idade)
print("Nome:", user2.nome, "\nIdade:", user2.idade, "\nMateria:", user2.materia)
