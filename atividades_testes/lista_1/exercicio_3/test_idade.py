from lista_1.exercicio_3.idade import maiorDeIdade

def test_maiorDeIdade():
    maior_18 = maiorDeIdade(25)
    assert maior_18 == True

def test_menorDeIdade():
    menor_18 = maiorDeIdade(16)
    assert menor_18 == False