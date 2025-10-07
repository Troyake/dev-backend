class Funcionario:
    def __init__(self, nome, salario):
        self.__nome = nome
        self.__salario = salario

    def get_nome(self):
        return self.__nome

    def get_salario(self):
        return self.__salario

    def atualizar_salario(self, valor):
        self.__salario += valor


class Gerente(Funcionario):
    def __init__(self, nome, salario, departamento, sucursal):
        super().__init__(nome, salario) 
        self.__departamento = departamento
        self.__sucursal = sucursal

    def mostrar_departamento(self):
        return f"Departamento: {self.__departamento}\nSucursal: {self.__sucursal}"



colaborador = Gerente('Carlos', 3000, 'T.I', 'Mogi-Guaçu')

print("Nome:", colaborador.get_nome())
print(colaborador.mostrar_departamento())
print("Salário atual:", colaborador.get_salario())

colaborador.atualizar_salario(500)
print("Salário após aumento:", colaborador.get_salario())
