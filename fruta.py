from fruta_class import Fruta

fruta0 = Fruta("Uva")
fruta1 = Fruta("Abacaxi")
fruta2 = Fruta("Morango")
fruta3 = Fruta("Cereja")

print("=============================================")

print("Bem-vindo ao Kitando Senai!")

nome = input("Digite seu nome para começarmos: ")

print(f"{nome}, temos 4 destinos que combinam com você:"
'''
- Uva
- Abacaxi
- Morango
- Cereja
''')

lista_frutas = [fruta0, fruta1, fruta2, fruta3]
selecao = input("Digite o nome da fruta desejada: ")

encontrado = False
for fruta in lista_frutas:
    if selecao.lower() == fruta.fruta.lower():
        print(f"{nome}, a fruta escolhida {fruta.fruta} está disponível.")
        print("Volte sempre!")
        encontrado = True
        break

if not encontrado:
    print("Essa opção não está disponível nos nossos destinos.")
