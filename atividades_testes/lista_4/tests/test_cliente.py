def test_cliente_nome(cliente):
    assert cliente.nome == "Fernanda"

def test_cliente_idade(cliente):
    assert cliente.idade == 25

def test_cliente_email(cliente):
    assert cliente.email == "fernanda@email.com"