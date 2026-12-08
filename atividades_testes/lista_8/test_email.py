from unittest.mock import Mock
from lista_8.email import ServicoEmail

def enviar_email(servico, endereco_email, mensagem):
    return servico.enviar(endereco_email, mensagem)

def test_enviar_email():
    servico = Mock(ServicoEmail)

    enviar_email(servico, "usuario@exemplo.com", "Bem-vindo ao sistema!")

    servico.enviar.assert_called_once()
    assert servico.enviar.call_count == 1