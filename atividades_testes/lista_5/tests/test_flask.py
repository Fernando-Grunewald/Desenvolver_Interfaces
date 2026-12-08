import pytest
from flask import Flask

@pytest.fixture
def app():
    flask_app = Flask(__name__)

    flask_app.config.update(TESTING=True, SECRET_KEY="chave-exclusiva-dos-testes")

    return flask_app

def test_chave_secreta(app):
    assert (app.config["SECRET_KEY"] == "chave-exclusiva-dos-testes")

def test_aplicacao_criada(app):
    assert app is not None
    assert app.config["TESTING"] is True