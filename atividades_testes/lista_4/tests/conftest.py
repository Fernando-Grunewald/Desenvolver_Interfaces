import pytest
from lista_4.models.cliente import Cliente
from lista_4.models.aluno import Aluno, Curso
from lista_4.models.usuario import Usuario, Sistema
from lista_4.models.estoque import Estoque
from lista_4.models.produto import Produto, Vendas

@pytest.fixture()
def cliente():
    return Cliente("Fernanda", "fernanda@email.com", 25)


@pytest.fixture()
def aluno():
    return Aluno("Roberto", 8.5)

@pytest.fixture()
def curso():
    return Curso("Python", 40)


@pytest.fixture()
def usuario():
    return Usuario("Carlos", "carlos@email.com")

@pytest.fixture()
def sistema(usuario):
    return Sistema(usuario)

@pytest.fixture(scope="module") # permite compartilhar alterações de um teste para o seguinte
def produto():
    return Estoque("Mouse", 10)

@pytest.fixture()
def grande_produto():
    return Produto("Monitor", 900.00)

@pytest.fixture()
def venda(grande_produto):
    return Vendas(grande_produto, 2)