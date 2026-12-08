import bcrypt
from datetime import date, datetime

class UsuarioService:
    def __init__(self, repository):
        self.repository = repository

    def autenticar(self, usuario, senha):
        resultado = self.repository.buscar_por_usuario(usuario)

        if not resultado:
            return None
        
        usuario_id = resultado[0]
        nome_usuario = resultado[1]
        senha_hash = resultado[2]
        data_nascimento = resultado[3]
        perfil = resultado[4]

        senha_valida = bcrypt.checkpw(senha.encode(), senha_hash.encode())

        if not senha_valida:
            return None
        
        return {
            "id": usuario_id,
            "usuario": nome_usuario,
            "data_nascimento": data_nascimento,
            "perfil": perfil
        }
    
    def gerar_hash_senha(self, senha):
        self.validar_senha(senha)
        return bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()
    
    def cadastrar(self, usuario, senha, data_nascimento, perfil="usuario"):
        if self.repository.existe(usuario):
            raise ValueError("Usuário já existe!")
        
        self.validar_data_nascimento(data_nascimento)
        
        senha_hash = self.gerar_hash_senha(senha)

        return self.repository.criar(
            usuario = usuario, 
            senha_hash = senha_hash, 
            data_nascimento = data_nascimento, 
            perfil = perfil)
        
    def validar_senha(self, senha):
        if self.senha is None or self.senha == "":
            raise ValueError("Digite uma senha!")
        
        if len(senha) < 6:
            raise ValueError("Sua senha precisa de no mínimo 6 caracteres.")
        
        if not any(caractere.isupper() for caractere in senha):
            raise ValueError("Sua senha precisa de uma letra em caixa alta.")
        
        if not any(caractere.isdigit() for caractere in senha):
            raise ValueError("Sua senha precisa de algum número.")
    
    def listar_todos(self):
        return self.repository.listar_todos()
    
    def buscar_por_id(self, usuario_id):
        return self.repository.buscar_por_id(usuario_id)

    def atualizar(self, usuario_id, usuario, data_nascimento, perfil, senha=None, imagem=None):
        senha_hash = None

        if senha:
            senha_hash = self.gerar_hash_senha(senha)

        self.repository.atualizar(usuario_id=usuario_id, usuario=usuario, data_nascimento=data_nascimento, perfil=perfil, senha_hash=senha_hash)

        if imagem:
            self.repository.salvar_imagem(usuario_id=usuario_id,imagem=imagem)

    def excluir(self, usuario_id):
        usuario = self.repository.buscar_por_id(usuario_id)

        if not usuario:
            raise ValueError("Usuário não encontrado")
        
        self.repository.excluir(usuario_id)

    def validar_data_nascimento(self, data_nascimento):
        nascimento = date.fromisoformat(data_nascimento)
        hoje = date.today()
        idade = hoje.year - nascimento.year
        if idade < 16:
            raise ValueError("O usuário deve ter no mínimo 16 anos")
        elif idade >= 118:
            raise ValueError("A idade informada não pode superar 117 anos.")
                
    def atualizar_perfil(self, usuario_id, usuario, data_nascimento, senha=None, imagem=None):
        senha_hash = None
        if senha:
            senha_hash = self.gerar_hash_senha(senha)
        self.validar_data_nascimento(data_nascimento)
        self.repository.atualizar_perfil(usuario_id=usuario_id, usuario=usuario, data_nascimento=data_nascimento, senha_hash=senha_hash)

        if imagem:
            self.repository.salvar_imagem(usuario_id=usuario_id, imagem=imagem)
    
    def buscar_imagem(self, usuario_id):
        return self.repository.buscar_imagem(usuario_id)