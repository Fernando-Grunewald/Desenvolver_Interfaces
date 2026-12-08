class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        
    def calcular_total(self, preco, quantidade):
        total = preco * quantidade
        
        return total
    
    def aplicar_desconto(self, porcentagem_desconto):
        valor_descontado = self.preco * (porcentagem_desconto / 100) 
        self.preco -= valor_descontado

    def verificar_estoque(self, quantidade):
        if quantidade > 0:
            return True
        else:
            return False