class Agenda:
    instrucao = 0
    def __init__(self, nome, telefone, endereco):
        self.nome = nome
        self.telefone = telefone
        self.endereco = endereco   
        Agenda.instrucao += 1