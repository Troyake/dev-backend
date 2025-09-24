# POO
# nome = 'Otavio'
# email = 'teste@senai'
# senha = 'teste123'

class Usuario:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha   

    def exibir_dados(self):
        print(f"Nome: {self.nome}\nEmail: {self.email}")

    def alterar_senha(self):
        nova_senha = input("Digite sua nova senha: ")
        self.senha = nova_senha
        print("Senha alterada com sucesso!")

    def autenticar(self):
        inserir_email = input("Digite seu email: ")
        inserir_senha = input("Digite sua senha: ")
        
        if inserir_email == self.email and inserir_senha == self.senha:
            return True
        else:
            print("Email ou senha incorretos.")
            return False
    
    def __str__(self):
        return f"Usuário: {self.nome} - {self.email}"

user1 = Usuario('Otavio', 'otavio@teste', 'teste123')
user2 = Usuario('Guilherme', 'gui@teste', 'teste123')


print("\U0001F7E2 Exibindo dados dos Usuários...")
user1.exibir_dados()
user2.exibir_dados()

print("\U0001F7E1 Alterando senha do Usuário...")
user1.alterar_senha()
user2.alterar_senha()

print("\U0001F7E2 Testando autenticação...")
if user1.autenticar():
    print("Logando...")
print(user1)

if user2.autenticar():
    print("Logando...")
print(user2)


