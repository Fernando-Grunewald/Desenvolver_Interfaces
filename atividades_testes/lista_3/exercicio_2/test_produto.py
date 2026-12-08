import pytest
from lista_3.exercicio_2.produto import Produto

@pytest.fixture
def produto_teclado():
    return Produto("Teclado", 150.00, 5) 

def test_nome_produto(produto_teclado):
    assert produto_teclado.nome == "Teclado"
    
def test_preco_produto(produto_teclado):
    assert produto_teclado.preco == 150.00
    
def test_quantidade_produto(produto_teclado):
    assert produto_teclado.quantidade == 5
    
def test_calcular_total(produto_teclado):
    assert produto_teclado.calcular_total() == 750.00

def test_calcular_total_2(produto_teclado):
    total = produto_teclado.calcular_total()
    assert total == 750.00