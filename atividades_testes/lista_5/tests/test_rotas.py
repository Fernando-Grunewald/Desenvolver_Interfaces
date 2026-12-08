import pytest
from flask import Flask

@pytest.fixture
def client(app_teste):
    return app_teste.test_client()

def test_pagina_inicio_200(client): # teste para ver se a pagina inicial retorna 200 (carregou né)
    pagina = client.get("/inicio")
    assert pagina.status_code == 200

def test_pagina_inicio_mensagem(client):
    pagina = client.get("/inicio")
    assert pagina.get_data(as_text=True) == "Bem-vindo ao sistema"

def test_pagina_inicial(client):
    pagina = client.get("/inicial")
    assert pagina.get_data(as_text=True) == "Página inicial"
    assert pagina.status_code == 200

def test_pagina_sobre(client):
    pagina = client.get("/sobre")
    assert pagina.get_data(as_text=True) == "Sobre o sistema"
    assert pagina.status_code == 200


