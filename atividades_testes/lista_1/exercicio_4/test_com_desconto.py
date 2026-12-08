from lista_1.exercicio_4.com_desconto import comDesconto

def test_calcular_desconto():
    teste_preco = comDesconto(200, 10)
    assert teste_preco == 180