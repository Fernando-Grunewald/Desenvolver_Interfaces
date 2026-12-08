from unittest.mock import patch
from servico import obter_dados

def test_obter_dados():
    with patch("servico.consultar_api", return_value="Dados simulados"):
        resultado = obter_dados()

    assert resultado == "Dados simulados"
    
