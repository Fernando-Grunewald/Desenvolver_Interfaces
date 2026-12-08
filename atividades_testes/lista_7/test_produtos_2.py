import pytest

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def retornar_nome(self):
        return self.nome

    def retornar_preco(self):
        return self.preco

    def retornar_preco_descontado(self):
        return self.preco - (self.preco * 0.10)
    
@pytest.mark.integration
def test_nome_produto():
    produto = Produto("Picolé Eskimó", 10)
    assert produto.retornar_nome() == "Picolé Eskimó"

@pytest.mark.smoke
def test_preco_produto():
    produto = Produto("Picolé Eskimó", 10)
    assert produto.retornar_preco() == 10

@pytest.mark.slow
def test_desconto_produto():
    produto = Produto("Picolé Eskimó", 10)
    assert produto.retornar_preco_descontado() == 9
