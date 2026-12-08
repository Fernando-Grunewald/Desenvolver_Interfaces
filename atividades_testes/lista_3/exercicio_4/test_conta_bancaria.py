import pytest
from lista_3.exercicio_4.conta_bancaria import ContaBancaria

@pytest.fixture()
def conta():
    conta = ContaBancaria("Mariana", 500.00)

    print(f"Preparando conta de titular {conta.titular}.")

    yield conta

    print("Preparamento concluído! Tudo pronto.")

def test_deposito_e_consulta(conta):

    assert conta.titular == "Mariana"
    assert conta.saldo == 500.00

    conta.depositar(300)

    assert conta.consultar_saldo() == 800.00