def test_nome(produto):
    assert produto.produto == "Mouse"

def test_quantidade(produto):
    assert produto.quantidade == 10

def test_adicionar_estoque(produto):
    produto.adicionar_estoque(20)

def test_quantidade_atualizada(produto):
    assert produto.quantidade == 30