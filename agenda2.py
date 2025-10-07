from agenda_class import Agenda

contatos = []

def exibir_contatos():
    if not contatos:
        print("Nenhum contato cadastrado.\n")
        return
    print("\nContatos cadastrados:")
    i = 0
    while i < len(contatos):
        contato = contatos[i]
        print(f"{i + 1}. Nome: {contato.nome} | Telefone: {contato.telefone} | Endereço: {contato.endereco}")
        i += 1
    print()

while True:
    print("====== AGENDA DE CONTATOS ======")
    print("1 - Adicionar contato")
    print("2 - Atualizar contato")
    print("3 - Excluir contato")
    print("4 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        endereco = input("Endereço: ")
        novo_contato = Agenda(nome, telefone, endereco)
        contatos.append(novo_contato)
        print("Contato adicionado com sucesso!\n")

    elif opcao == '2':
        exibir_contatos()
        if contatos:
            try:
                indice = int(input("Digite o número do contato que deseja atualizar: ")) - 1
                if 0 <= indice < len(contatos):
                    nome = input("Novo nome: ")
                    telefone = input("Novo telefone: ")
                    endereco = input("Novo endereço: ")
                    contatos[indice].nome = nome
                    contatos[indice].telefone = telefone
                    contatos[indice].endereco = endereco
                    print("Contato atualizado com sucesso!\n")
                else:
                    print("Número de contato inválido.\n")
            except ValueError:
                print("Por favor, digite um número válido.\n")

    elif opcao == '3':
        exibir_contatos()
        if contatos:
            try:
                indice = int(input("Digite o número do contato que deseja excluir: ")) - 1
                if 0 <= indice < len(contatos):
                    contato_removido = contatos.pop(indice)
                    print(f"Contato '{contato_removido.nome}' removido com sucesso!\n")
                else:
                    print("Número de contato inválido.\n")
            except ValueError:
                print("Por favor, digite um número válido.\n")

    elif opcao == '4':
        print(f"Saindo... Total de contatos criados: {Agenda.instrucao}")
        break

    else:
        print("Opção inválida. Tente novamente.\n")
