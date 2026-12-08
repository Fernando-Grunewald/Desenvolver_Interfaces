class ServicoPedido:
    def cadastrar(self, numero, cliente, valor):
        return {
            "numero": numero,
            "cliente": cliente,
            "valor": valor,
        }