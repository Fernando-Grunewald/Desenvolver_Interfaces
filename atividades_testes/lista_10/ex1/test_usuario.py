from unittest.mock import Mock
from usuario_controller import UsuarioController

def test_cadastrar_usuario():
    servico_email = Mock()
    controller = UsuarioController(servico_email)

    resultado = controller.cadastrar_usuario("Fernando", "tails@hotmail.com")

    servico_email.enviar.assert_called_once_with(
        "tails@hotmail.com",
        "Bem-vindo, Fernando! Seu cadastro foi confirmado.",
    )
    assert resultado == {
        "nome": "Fernando",
        "email": "tails@hotmail.com",
        "status": "cadastrado",
    }