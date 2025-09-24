# #Nome e Idade
# #nome =  str (input ("Digite seu nome: "))
# #idade = int(input("Digite sua idade: "))
# #calcule em quantos ano terá 100 anos
# #a = 100 - idade
# print("Em", 100-idade, "anos eu terei 100 anos")

# #verifique se idade é igual ou maior que 18
# print("Sou maior de 18 anos?", idade >= 18)

# #Use operadores logicos para verificar se a idade está entre 13 e 19 anos
# print("Minha idade está entre 13 e 19", idade >= 13 and idade <= 19)

# #Aplique operadores de atribuição para aumentar a idade em 5 anos
# #idade += 5
# print("Idade mais 5 anos", idade)

# #Teste operadores de associação verificando se a leta "a" está no nome
# print("A letra A está no seu nome?", 'a' in nome)

#Condicionais
nota = int(input("Qual foi sua nota?: "))

if nota >= 90:
    print("Aprovado com excelência!")
elif nota >= 60:
    print("Aprovado")
else: 
    print("Reprovado")