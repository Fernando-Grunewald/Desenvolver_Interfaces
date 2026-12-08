import pytest

class Pedido:
    def __init__(self, numero, valor):
        self.numero = numero
        self.valor = valor

    def calcular_total(self):
        return self.valor

@pytest.mark.smoke
def test_calcular_total_basico():
    pedido = Pedido("1012", 31.99)
    assert pedido.calcular_total() == 31.99


@pytest.mark.integration
def test_numero_pedido():
    pedido = Pedido("1012", 256)
    assert pedido.numero == "1012"
    assert pedido.calcular_total() == 256


@pytest.mark.slow
def test_calcular_total_valor_decimal():
    pedido = Pedido("1013", 99.99)
    assert pedido.calcular_total() == 99.99


# python -m pytest --collect-only | coleta todos os testes!