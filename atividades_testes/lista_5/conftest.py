import pytest
from flask import Flask, url_for

def criar_app():
    app = Flask(__name__)
    
    app.config.update(TESTING=True, SECRET_KEY="chave-exclusiva-dos-testes")
    
    @app.route("/inicio")
    def inicio():
        return "Bem vindo ao sistema.", 200
    
    return app

class ControllerProduto:
    def __init__(self, app):
        self.rotas = [
            ("/produtos", "produtos", self.produtos)
        ]

        for rota, endpoint, funcao in self.rotas:
            app.add_url_rule(
                rota,
                endpoint,
                funcao
            )

    def produtos(self):
        return "Lista de produtos cadastrados"
    
class ControllerUsuario:
    def __init__(self, app):
        self.rotas = [
            ("/usuarios", "usuarios", self.usuarios),
            ("/usuarios/novo", "cadastrar", self.cadastrar)
        ]

        for rota, endpoint, funcao in self.rotas:
            app.add_url_rule(
                rota,
                endpoint,
                funcao
            )

    def usuarios(self):
        return "Lista de usuários"

    def cadastrar(self):
        return "Cadastro de usuário"

@pytest.fixture
def app_teste():
    flask_app = Flask(__name__)
    flask_app.config.update(TESTING=True, SECRET_KEY="chave-exclusiva-dos-testes")

    @flask_app.route("/inicio")
    def inicio():
        return "Bem-vindo ao sistema"
    
    @flask_app.route("/inicial")
    def pagina_inicial():
        return "Página inicial"
    
    @flask_app.route("/sobre")
    def sobre():
        return "Sobre o sistema"
    
    ControllerProduto(flask_app)
    ControllerUsuario(flask_app)

    return flask_app


        



