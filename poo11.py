class Usuario:
    def __init__(self, senha):
        self.__senha = senha

    def update_senha(self, antiga, nova):
        if antiga == self.__senha:
            self.__senha = nova
            print("Senha alterada com sucesso!")
        else:
            print("Senha divergente!")

    def login(self, senha):
        if senha == self.__senha:
            print("Login realizado com sucesso!")
        else:
            print("Dados incorretos!")


user1 = Usuario(1234)

# Login inicial
senha_login = int(input("Digite sua senha para logar: "))
user1.login(senha=senha_login)

# Atualizar senha
senha_antiga = int(input("Digite sua senha atual: "))
senha_nova = int(input("Digite sua nova senha: "))
user1.update_senha(antiga=senha_antiga, nova=senha_nova)

# Novo login com nova senha
nova_tentativa = int(input("Digite sua senha para logar: "))
user1.login(senha=nova_tentativa)
