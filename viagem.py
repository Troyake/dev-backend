from viagem_class import Viagem_Class

Viagem_0 = Viagem_Class("Roma")
Viagem_1 = Viagem_Class("Gramado")
Viagem_2 = Viagem_Class("Tokio")
Viagem_3 = Viagem_Class("Egito")
Viagem_4 = Viagem_Class("Londres")

print("============================================="
      '''
      ''')

print("Bem vindo a OGS Viagens")

viajante = input("Digite seu nome para começarmos: ")

print(f"{viajante} Temos 5 destinos que combinam contigo:"
'''
[0] Roma
[1] Gramado
[2] Tokio
[3] Egito
[4] Londres

''')
selecao = int(input("Selecione o número da viagem desejada: "))
lista_viagem = [Viagem_0, Viagem_1, Viagem_2, Viagem_3, Viagem_4]
opcao_selecionada = int(selecao)
for opcao in lista_viagem:
    if opcao_selecionada >= 5:
        print("Essa opção não está disponível no nossos destinos")
        break
    if opcao_selecionada <= 4:
        print(f"{viajante} sua viagem para {lista_viagem[opcao_selecionada].destino} está marcada.")
        print("Volte Sempre!")
        break


