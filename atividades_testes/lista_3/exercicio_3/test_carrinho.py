import pytest
from lista_3.exercicio_3.carrinho import Carrinho

@pytest.fixture(scope="function") # function faz com que o teste de cima e o de baixo não tenham a mesma instancia de classe
def carrinho():
    return Carrinho()

def test_adicionar_produto(carrinho):
    carrinho.adicionar("Tablet")
    carrinho.adicionar("Celular")
    
    assert carrinho.produtos[0] == "Tablet"
    
def test_carrinho_esvaziou(carrinho):
    assert carrinho.quantidade_produtos() == 0