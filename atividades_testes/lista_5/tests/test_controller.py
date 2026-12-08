import pytest
from flask import Flask

@pytest.fixture()
def app(app_teste):
    return app_teste.test_client()

def test_rota_produtos(app):
    produtos = app.get("/produtos")
    assert produtos.status_code == 200
    assert produtos.get_data(as_text=True) == "Lista de produtos cadastrados"