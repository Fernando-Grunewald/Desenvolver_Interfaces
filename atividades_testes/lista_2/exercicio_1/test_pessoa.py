from lista_2.exercicio_1.pessoa import Pessoa

def test_atributos_pessoa():
    pessoa = Pessoa("Mariana", 22)

    assert pessoa.nome == "Mariana"
    assert pessoa.idade == 22
