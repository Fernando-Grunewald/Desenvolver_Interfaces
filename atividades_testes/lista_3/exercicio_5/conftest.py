import pytest
from lista_3.exercicio_5.sistema import Usuario, Sistema

@pytest.fixture
def usuario():
    return Usuario("Fernando", "fegrunevald@gmail.com")

@pytest.fixture
def sistema(usuario):
    return Sistema(usuario)

