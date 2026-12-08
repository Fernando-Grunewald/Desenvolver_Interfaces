from lista_2.exercicio_5.calcular_total import Produto

def test_atributos():
    shampoo = Produto("Tresemé", 19.90, 6)
    
    assert shampoo.nome == "Tresemé"
    assert shampoo.preco == 19.90
    assert shampoo.quantidade == 6

def test_com_estoque():
    shampoo = Produto("Tresemé", 19.90, 6)

    em_estoque = shampoo.verificar_estoque(6)

    assert em_estoque == True
    
def test_sem_estoque():
    shampoo = Produto("Tresemé", 19.90, 0)
    
    em_falta = shampoo.verificar_estoque(0)
    
    assert em_falta == False

def test_calculo_total():
    salgadinho = Produto("Ruffles Churrasco", 9.95, 20)
    
    total = salgadinho.calcular_total(9.95, 20)
    
    assert total == 199
    
def test_desconto():
    azeite = Produto("Azeite Extra Virgem", 40, 15)
    azeite.aplicar_desconto(10)
    
    assert azeite.preco == 36