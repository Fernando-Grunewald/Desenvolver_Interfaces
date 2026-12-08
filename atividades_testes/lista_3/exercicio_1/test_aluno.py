import pytest
from lista_3.exercicio_1.aluno import Aluno

@pytest.fixture
def aluno_lucas():
    return Aluno("Lucas", 21, "Análise e Desenvolvimento de Sistemas")

def test_atributos_corretos(aluno_lucas):
    assert aluno_lucas.nome == "Lucas"
    assert aluno_lucas.idade == 21
    assert aluno_lucas.curso == "Análise e Desenvolvimento de Sistemas"

