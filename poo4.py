class Produto:
    def __init__(self, nome, preco):
        self.__nome = nome
        self.__preco = preco

    # Getter
    def get_preco(self):
        return self.__preco
    
    def get_nome(self):
        return self.__nome
    
    # Setter
    def desconto(self):
        self.__preco = self.__preco*(90/100)
        return self.__preco
    
prod1 = Produto('Chocolate', 30)
prod2 = Produto('Panettone', 50)

print("Nome do Produto:", prod1.get_nome())
print("Preço do Produto:", prod1.get_preco())
print("Preço do Produto com Desconto:", prod1.desconto())
print("Nome do Produto:", prod2.get_nome())
print("Preço do Produto:", prod2.get_preco())
print("Preço do Produto com Desconto:", prod2.desconto())