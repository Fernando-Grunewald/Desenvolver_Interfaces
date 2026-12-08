class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        
    def calcular_total(self):
        total = self.preco * self.quantidade
        return total