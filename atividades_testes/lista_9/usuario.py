def consultar_usuario():
    return {
        "id": 1,
        "nome": "Usuário",
    }

def obter_nome_usuario():
    usuario = consultar_usuario()
    return usuario["nome"]