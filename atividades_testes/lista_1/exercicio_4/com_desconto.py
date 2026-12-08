def comDesconto(preco_inicial, porcentagem_desconto):
    desconto = preco_inicial * (porcentagem_desconto / 100)
    preco_descontado = preco_inicial - desconto
    return preco_descontado
