'''nome = input("Digite seu nome: ")
idade = input("Digite sua idade: ")

with open("usuarios.txt", "a") as arq:
    arq.write(f"nome: {nome}\nidade: {idade}\n")

with open('usuarios.txt', 'r') as arq:
    for linha in arq:
        print(linha.strip())

with open('usuarios.txt', 'r') as arq:
    linhas = arq.readlines()
    print(linhas)

with open('usuarios.txt', 'r') as arq:
    linhas = [linha.strip() for linha in arq.readlines()]
    print(linhas)

# Le
with open('usuarios.txt', 'r') as arq:
    linhas = arq.readlines()

# Modifica
nomes_formatados = []
for linha in linhas:
    nome, idade = linha.strip().split(";")
    nomes_formatados.append(f"{nome.upper()};{idade}\n")

# Escreve de volta
with open("usuarios.txt", "w") as arq:
    arq.writelines(nomes_formatados)

with open("novo.txt", "x") as arq:
    arq.write("Arquivo novo criado!\n")'''

try:
    with open("log.txt", "x") as arq:
        arq.write("Arquivo criado com sucesso meu chapa!\n")
except FileExistsError:
    print("O arquivo log.txt já existe.")