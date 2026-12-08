class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario

    def aumentar_salario(self, porcentagem):
        salario_aumentado = self.salario * (1 + (porcentagem / 100))
        return salario_aumentado
        