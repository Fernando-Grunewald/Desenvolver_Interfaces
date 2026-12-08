class Usuario:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def consultar_dados(self):
        return {
            "nome": self.nome,
            "idade": self.idade,
        }