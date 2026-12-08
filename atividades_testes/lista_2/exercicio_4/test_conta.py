from lista_2.exercicio_4.conta import ContaBancaria
import pytest

def test_deposito_atualizado():
    conta_fernando = ContaBancaria("Fernando", 200)

    conta_fernando.depositar(200)

    assert conta_fernando.titular == "Fernando"
    assert conta_fernando.saldo == 400

def test_saque_impossivel():
    conta_fernando = ContaBancaria("Fernando", 200)

    with pytest.raises(ValueError, match="Saldo insuficienti."):
        conta_fernando.sacar(320)
        
def test_saque_maximo_possivel():
    conta_fernando = ContaBancaria("Fernando", 194)
    
    conta_fernando.sacar(194)
    
    assert conta_fernando.saldo == 0