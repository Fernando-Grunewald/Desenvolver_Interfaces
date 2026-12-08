from lista_8.produto import ServicoProduto
from unittest.mock import Mock

def test_listar_produtos():
    servico = ServicoProduto()
    produtos_mock = [
        {"id": 1, "nome": "Iphone", "preco": 7599.0},
        {"id": 2, "nome": "Xiomi", "preco": 2899.0},
        {"id": 3, "nome": "Samsung", "preco": 4499.0},
    ]

    servico.listar = Mock(return_value=produtos_mock)
    resultado = servico.listar()

    assert len(resultado) == 3
    assert [produto["nome"] for produto in resultado] == [
        "Iphone",
        "Xiomi",
        "Samsung",
    ]