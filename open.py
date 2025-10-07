# Lendo e mostrando nomes
'''with open('alunos.txt', 'r') as arq:
    for linha in arq:
        print(linha.strip())

# SobrEscrevendo
with open('alunos.txt', 'w') as arq:
    arq.write("Ola, Marilene, hoje a noite, muito vinho, tainha e...muito...\n")

# Adicionando
with open('alunos.txt', 'a') as arq:
    arq.write("Cria vergonha nesse cara, vagabundo\n")'''

# SobrEscrevendo
linhas = ['Joao\n', 'Ichigo\n', 'Rukia\n']
with open('participantes.txt', 'w') as arq:
    arq.writelines(linhas)

