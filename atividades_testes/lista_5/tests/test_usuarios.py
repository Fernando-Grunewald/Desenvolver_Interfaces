import pytest

@pytest.fixture
def client(app_teste):
    return app_teste.test_client()

def test_pagina_usuarios(client):
    pagina = client.get("/usuarios")
    assert pagina.get_data(as_text=True) == "Lista de usuários"
    assert pagina.status_code == 200

def test_pagina_cadastrar(client):
    pagina = client.get("usuarios/novo")
    assert pagina.get_data(as_text=True) == "Cadastro de usuário"
    assert pagina.status_code == 200