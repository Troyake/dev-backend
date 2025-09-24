vendedor = 'Fernando'
vendas = 400
meta = 500

# Criação do 'molde'
class Vendedor:
    def __init__(self, nome, vendas, meta):
        self.nome = nome
        self.vendas = vendas
        self.meta = meta
    
    def bateu_meta(self):
        return self.vendas >= self.meta

# Criação de um objeto da classe - instanciar
v1 = Vendedor(vendedor, vendas, meta)

# Usando o metodo 
if v1.bateu_meta():
    print("Você bateu a meta!")
else:
    print(f"Você vendeu R${v1.vendas}, faltam R${v1.meta - v1.vendas}")
