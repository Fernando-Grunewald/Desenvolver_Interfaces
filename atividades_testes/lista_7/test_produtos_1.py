import pytest

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def calcular_preco(self):
        return self.preco

@pytest.mark.skip(reason="Testando funcionalidade do reason por meio do exercício.")
def test_calcular_preco():
    produto = Produto("Doritos", 11.99)

    assert produto.calcular_preco() == 11.99

def test_nome_produto():
    produto = Produto("Ruffles", 8.99)

    assert produto.nome == "Ruffles"