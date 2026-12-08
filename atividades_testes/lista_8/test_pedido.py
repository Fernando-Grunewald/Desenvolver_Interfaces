from unittest.mock import Mock
from lista_8.pedido import ServicoPedido

def test_cadastrar_pedido():
    servico = Mock(ServicoPedido)

    servico.cadastrar(numero=1001, cliente="Carlos", valor=250)

    servico.cadastrar.assert_called_with(numero=1001, cliente="Carlos", valor=250)
    servico.cadastrar.assert_called_once_with(numero=1001, cliente="Carlos", valor=250)