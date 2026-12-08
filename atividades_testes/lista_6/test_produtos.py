import pytest

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def aplicar_desconto(self, porcentagem):
        return self.preco - (self.preco * porcentagem / 100)

@pytest.mark.parametrize(
    "porcentagem, resultado",
    [
        (5, 950),
        (10, 900),
        (15, 850),
        (20, 800),
        (50, 500),
    ]
    )

def test_aplicar_desconto(porcentagem, resultado):
    produto = Produto("16 Giga Ram", 1000)
    total = produto.aplicar_desconto(porcentagem)

    assert total == resultado



