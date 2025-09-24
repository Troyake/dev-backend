# Criar um programa que simula lista de compras:
# criar uma lista vazia chamada lista de compras
# perguntar ao user (em loop) quais itens deseja adicionar à lista
# quando digitar 'sair', o programa deve parar de pedir novos itens
# ao final o programa deve exibir todos os itens da lista em ordem alfabetica, mostrar quantos itens foram adicionados

lista_compras = []

while True:
    item = input('Digite o item para adicionar à lista ou "sair": ')
    
    if item.lower() == 'sair':
        break
    lista_compras.append(item)

lista_compras.sort() 

print("\nLista de compras:")
for item in lista_compras:
    print(item)

print(f"\nTotal de itens adicionados: {len(lista_compras)}")

