import pytest

class Calculadora():
    def dividir(self, valor_1, valor_2):
        return valor_1 / valor_2

@pytest.mark.xfail(strict=True, reason="Exercício 4: Esperado falha pelo strict.")
def test_dividir():
    calculo = Calculadora(32, 4)

    assert calculo.dividir() == 8

