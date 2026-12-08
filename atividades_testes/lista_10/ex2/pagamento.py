class ServicoPagamento:
    def realizar_pagamento(self, valor):
        if valor <= 0:
            raise ValueError("Valor do pagamento inválido")
        return f"Pagamento de {valor} realizado com sucesso"