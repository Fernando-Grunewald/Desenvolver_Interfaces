def test_verificar_atributos_produto(grande_produto):
    assert grande_produto.nome == "Monitor"
    assert grande_produto.preco == 900.00

def test_verificar_quantidade(venda):
    assert venda.quantidade == 2

def test_calcular_total(venda):
    total = venda.calcular_total()
    assert total == 1800.00