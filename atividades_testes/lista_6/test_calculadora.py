import pytest

class Calculadora():
    def multiplicar(self, valor_1, valor_2):
        return valor_1 * valor_2

@pytest.mark.parametrize(
        "valor_1, valor_2, resultado",
        [
            (6, 6, 36),
            (0, 71, 0),
            (10, 20, 200),
            (9, 3, 27),
            (1, 12, 12),
        ]
)

def test_multiplicar(valor_1, valor_2, resultado):
    calculadora = Calculadora()

    total = calculadora.multiplicar(valor_1, valor_2)
    assert total == resultado
