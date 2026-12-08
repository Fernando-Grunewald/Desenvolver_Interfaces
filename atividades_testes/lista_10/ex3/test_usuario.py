from usuario import Usuario
from usuario_controller import UsuarioController

def test_obter_usuario(monkeypatch):
    usuario = Usuario("Fernando", 20)
    controller = UsuarioController(usuario)

    def dados_simulados():
        return {"nome": "Simulando", "idade": 26}

    monkeypatch.setattr(usuario, "consultar_dados", dados_simulados)
    resultado = controller.obter_usuario()

    assert resultado == {"nome": "Simulando", "idade": 26}