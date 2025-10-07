from livros_classe import Livro

livro_0 = Livro("Harry Potter e o Cálice de Fogo")
livro_1 = Livro("O morro dos Ventos Uivantes")
livro_2 = Livro("O Alquimista")
livro_3 = Livro("Memórias Postumas de Brás Cubas")
livro_4 = Livro("A Estrela")
livro_5 = Livro ("O Senhor dos Anéis - O retorno do Rei")
livro_6 = Livro("As Crônicas de Gelo e Fogo")
livro_7 = Livro("O Cortiço")
livro_8 = Livro("A Revolução dos Bichos")
livro_9 = Livro("O Caibalion")

print("=================================================================================================="
      '''
      ''')

print("Bem-vindo a Livraria Austral")

leitor = input("Digite seu nome para começarmos: ")

print(f"{leitor} Temos 5 destinos que combinam contigo:"
'''
[0] Harry Potter e o Cálice de Fogo
[1] O morro dos Ventos Uivantes
[2] O Alquimista
[3] Memórias Póstumas de Brás Cubas
[4] A Estrela
[5] O Senhor dos Anéis - O retorno do Rei
[6] As Crônicas de Gelo e Fogo
[7] O Cortiço
[8] A Revolução dos Bichos
[9] O Caibalion
''')

escolher = int(input("Digite o número do livro que deseja escolher: "))
lista_livro = [livro_0, livro_1, livro_2, livro_3, livro_4, livro_5, livro_6, livro_7, livro_8, livro_9]
opcoes = int(escolher)
for opcao in lista_livro:
    if opcoes >= 10:
        print("Digite um número válido!")
        break
    if opcoes <= 9:
        print(f"{leitor} - o livro selecionado foi - {lista_livro[opcoes].livro}")
        print("Aproveite o livro e boa leitura!")
        break

