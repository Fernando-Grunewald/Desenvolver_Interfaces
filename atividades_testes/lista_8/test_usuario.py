from unittest.mock import Mock
from lista_8.usuario import ServicoUsuario

def test_consultar_usuario():
    servico = ServicoUsuario()
    dados_falsos = {
        "id": 1,
        "nome": "Fernando",
        "email": "tails@hotmail.com",
    }

    servico.consultar = Mock(return_value=dados_falsos)
    resultado = servico.consultar(1)

    assert resultado == dados_falsos
    assert resultado["id"] == 1
    assert resultado["nome"] == "Fernando"
    assert resultado["email"] == "tails@hotmail.com"