class PagamentoController:
    def __init__(self, servico_pagamento):
        self.servico_pagamento = servico_pagamento

    def pagar(self, valor):
        try:
            return self.servico_pagamento.realizar_pagamento(valor)
        except ValueError as erro:
            return f"Erro ao processar pagamento: {erro}"