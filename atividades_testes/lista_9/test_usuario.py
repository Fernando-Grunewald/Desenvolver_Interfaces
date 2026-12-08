from unittest.mock import patch
from usuario import obter_nome_usuario


@patch(
    "usuario.consultar_usuario",
    return_value={"id": 1, "nome": "Maria"},
)
def test_obter_nome_usuario(mock_consultar_usuario):
    nome = obter_nome_usuario()

    assert nome == "Maria"
    mock_consultar_usuario.assert_called_once()