from unittest.mock import Mock
from pagamento_controller import PagamentoController

def test_pagamento_com_erro():
    servico_pagamento = Mock()
    servico_pagamento.realizar_pagamento.side_effect = ValueError("Saldo insuficiente")

    controller = PagamentoController(servico_pagamento)
    resultado = controller.pagar(100)

    servico_pagamento.realizar_pagamento.assert_called_once()
    assert resultado == "Erro ao processar pagamento: Saldo insuficiente"