# #Peça ao usuário um número e diga se ele é positivo, negativo ou zero
numero = int(input("Digite um número: "))

if numero > 0:
    print("O número é positivo")
elif numero == 0:
    print("Seu número é zero")
else:
    print("Seu numero é negativo")

#Pergunte a idade de uma pessoa e verifique condições
idade = int(input('Digite sua idade: '))

if idade < 13:
    print("Você é uma criança")
elif idade >= 13 and idade <= 17:
    print("Você é um adolescente")
else:
    print("Você é adulto")