from unittest.mock import Mock

def test_processar_pagamento():
    servico = Mock()
    servico.processar.side_effect = [
        "Pagamento aprovado",
        "Pagamento pendente",
        "Pagamento recusado",
    ]

    assert servico.processar(100) == "Pagamento aprovado"
    assert servico.processar(200) == "Pagamento pendente"
    assert servico.processar(300) == "Pagamento recusado"