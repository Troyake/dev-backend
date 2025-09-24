# # Remover duplicatas de uma lista

# numeros = [1, 2, 2, 3, 4, 4, 5, 1]

# sem_duplitadas = sorted(set(numeros))

# print (sem_duplitadas)

# # OU

# numeros = [5, 1, 2, 4, 3, 4, 5, 1]

# sem_duplitadas = list(set(numeros))

# print (sem_duplitadas)

# # Verficar elementos em comum

# lista1 = ['Ana', 'Carlos', 'João']
# lista2 = ['Maria', 'Carlos', 'Pedro']


# intersection = set(lista1).intersection(lista2)
# print(intersection)

# # Elementos exclusivos de uma lista

# lista3 = set(lista1).union(lista2)
# print(lista3 - set(lista2))

# # Palavras unicas de um texto: peça ao usuário para digitar uma frase e mostre todas as palavras unicas digitadas (sem repetição)

# frase = str(input("Digite uma frase: "))
# frase_quebrada = set(frase.split())
# print(frase_quebrada)

# Verificar caracteres únicos - peça ao usuário que digite uma palavra. Verifique se todos os caracters da palavra são diferente.

# palavra = str(input("Digite uma palavra: "))
# palavra2 = set(palavra)
# if len(palavra) == len(palavra2):
#     print("Todos os caracteres da palavra são diferentes.", palavra2)
# else:
#     print("Sua palavra tem caracteres repetidos.", palavra)

# # Cadastro simples - crie um dicionário chamado pessoa com as chaves

# pessoa = {
#     "nome": 'Otavio',
#     "idade": 25,
#     "cidade": 'Mogi Guaçu'
# }
# print (pessoa.items())
# print(pessoa.get("nome"))
# print(pessoa.get("idade"))
# print(pessoa.get("cidade"))

# Criei um dicionário, some os valores dos produtos e mostre o total

# precos = {
#     "banana": 3.50,
#     "maçã": 2.80,
#     "uva": 4.00
# }
# print(precos.get("banana") + precos.get("maçã") + precos.get("uva"))

# soma = precos.get("banana") + precos.get("maçã") + precos.get("uva")
# print ("O valor total é de:", soma)

# total = sum(precos.values())
# print(f"Total: {total:.2f}")

# Contando palvras

# frase = 'o rato roeu a roupa do rei de roma e a rainha de raiva roeu o resto'

# palavras = frase.split()

# dicionario = {}

# for i in palavras:
#     if i in dicionario:
#         dicionario[i]+= 1
#     else:
#         dicionario[i] = 1
# print(dicionario)


# Agenda de contatos

agenda = {
    "Valdir": ['11 400289022', '19 93417070'],
    "Lana del Rey": ['1 223 8940 9843', '1 432 83748 743']
}

for nome, numeros in agenda.items():
    print(f"{nome}:")
    for numero in numeros:
        print(f"  - {numero}")
