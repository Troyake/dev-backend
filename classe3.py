# classe
nome = 'Otavio'
email = 'teste@senai.com.br'
senha = 'teste123'

class Usuario:
    def __init__(self, nome, email, senha):
        self.nome = nome
        self.email = email
        self.senha = senha

    def exibir_dados(self):
        print(f"Nome: {self.nome} \nEmail:{self.email} \nSenha atual:{self.senha}")

    def alterar_senha(self):
        nova_senha =  str(input("Digite sua nova senha: "))
        self.senha = nova_senha
        return nova_senha
    
    def autenticar(self):
        inserir_email = str(input("Digite seu email: "))
        inserir_senha = str(input("Digite sua senha: "))
        if inserir_email == self.email and inserir_senha == self.senha:
            print("Senha e usuário correto, logando no sistema...")

        
    
user1 = Usuario(nome,email, senha)
user1.exibir_dados()
user1.alterar_senha()
if user1.autenticar():
    print("Logando...")