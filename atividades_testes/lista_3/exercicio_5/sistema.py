class Usuario:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

class Sistema:
    def __init__(self, usuario):
        self.usuario = usuario

    def obter_nome_usuario(self):
        return self.usuario.nome