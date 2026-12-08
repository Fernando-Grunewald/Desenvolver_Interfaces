class UsuarioController:
    def __init__(self, usuario):
        self.usuario = usuario

    def obter_usuario(self):
        return self.usuario.consultar_dados()