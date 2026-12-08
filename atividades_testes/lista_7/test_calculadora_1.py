import pytest

class Calculadora():
    def somar(self, valor_1, valor_2):
        return valor_1 + valor_2

@pytest.mark.parametrize(
        "valor_1, valor_2, resultado",
        [
            (6, 6, 12),
            (31, 1, 32),
            (10, 256, 266),
            (0, 67, 67),
            (1.5, 10.5, 12),
        ]
)

def test_somar(valor_1, valor_2, resultado):
    calculadora = Calculadora()

    total = calculadora.somar(valor_1, valor_2)
    assert total == resultado