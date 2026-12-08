class Carrinho:
    def __init__(self):
        self.produtos = []
        
    def adicionar(self, produto):
        self.produtos.append(produto)
        
    def quantidade_produtos(self):
        return len(self.produtos)