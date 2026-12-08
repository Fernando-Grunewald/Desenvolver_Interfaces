class Estoque:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def adicionar_estoque(self, quantia):
        self.quantidade += quantia

    def consultar_quantidade(self):
        return self.quantidade