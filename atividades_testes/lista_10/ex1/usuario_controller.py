class UsuarioController:
    def __init__(self, servico_email):
        self.servico_email = servico_email

    def cadastrar_usuario(self, nome, email):
        mensagem = f"Bem-vindo, {nome}! Seu cadastro foi confirmado."
        self.servico_email.enviar(email, mensagem)
        return {"nome": nome, "email": email, "status": "cadastrado"}