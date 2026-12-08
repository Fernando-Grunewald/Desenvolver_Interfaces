from lista_2.exercicio_3.veiculo import Carro, Veiculo

def test_veiculo_ligado():
    carro = Carro("Volkswagen", "T-Cross", 4)

    carro_funcional = carro.ligar("ligado")

    assert carro_funcional == True

    assert isinstance(carro, Veiculo)
    assert isinstance(carro, Carro)

def test_veiculo_desligado():
    carro = Carro("Fiat", "T-Uno", 2)

    carro_parado = carro.ligar("desligado")

    assert carro_parado == False


