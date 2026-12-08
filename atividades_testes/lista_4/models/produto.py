class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class Vendas(Produto):
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def calcular_total(self):
        total = self.produto.preco * self.quantidade
        return total