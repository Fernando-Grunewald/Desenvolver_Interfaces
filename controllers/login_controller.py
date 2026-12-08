from flask import render_template, request, redirect, url_for, session
from controllers.base_controller import BaseController
from database.connection import BancoMySQL

from repositories.login_repository import LoginRepository
from repositories.usuario_repository import UsuarioRepository
from repositories.auditoria_repository import AuditoriaRepository

from services.login_service import LoginService
from services.usuario_service import UsuarioService
from services.auditoria_service import AuditoriaService

class LoginController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/login', 'login', self.login),
            ('/entrar', 'entrar', self.entrar, ['POST']),
            ('/logout', 'logout', self.logout),
            ('/cadastro', 'cadastro', self.cadastro),
            ('/registrar', 'registrar', self.registrar, ['POST']),
        ]

        super().__init__(app)

        self.db = BancoMySQL()
        self.usuario_repository = UsuarioRepository(self.db)
        self.usuario_service = UsuarioService(self.usuario_repository)
        self.login_repository = LoginRepository(self.db)
        self.login_service = LoginService(self.login_repository)
        self.auditoria_repository = AuditoriaRepository(self.db)
        self.auditoria_service = AuditoriaService(self.auditoria_repository)

    def login(self):
        if session.get("usuario_logado"):
            return redirect(url_for("home"))
        return render_template("html_login/login.html")
    
    def logout(self):
        usuario_id = session.get("usuario_id")

        self.auditoria_service.registrar(
            usuario_id=usuario_id,
            acao="LOGOUT",
            entidade="LOGIN",
            entidade_id=usuario_id,
            descricao="Usuário realizou logout do sistema",
            ip=request.remote_addr
        )

        session.clear()
        return redirect(url_for("login"))
    
    def entrar(self):
        usuario = request.form.get("usuario")
        senha = request.form.get("senha")

        if not usuario or not senha:
            erro = "Preencha com seu email e senha"
            return render_template("html_login/login.html", erro=erro)
        
        usuario_valido = self.usuario_service.autenticar(usuario, senha)
        if usuario_valido:
            session["usuario_logado"] = True
            session["usuario_id"] = usuario_valido["id"]
            session["usuario"] = usuario_valido["usuario"]
            session["perfil_logado"] = usuario_valido["perfil"]
            self.login_service.registrar_login(usuario_valido["id"])

            # self.auditoria_service.registrar(
            #     usuario_id=usuario_valido["id"],
            #     acao="LOGOU_SUCESSO",
            #     entidade="LOGIN",
            #     entidade_id=usuario_valido["id"],
            #     descricao="Login realizado com sucesso",
            #     ip=request.remote_addr
            # )

            return redirect(url_for("home"))
        else:
            self.auditoria_service.registrar(
                usuario_id=None, 
                acao="LOGIN_FALHOU", 
                entidade="LOGIN",
                descricao="Usuário e/ou senha incorretos",
                ip=request.remote_addr)
            erro = "Usuário e/ou senha incorretos!"
            return render_template("html_login/login.html", erro=erro)
        
    def cadastro(self):
        return render_template("html_login/cadastro.html")
        
    def registrar(self):
        usuario = request.form.get("usuario")
        senha = request.form.get("senha")
        nascimento = request.form.get("nascimento")

        if not usuario or not senha or not nascimento:
            erro = "Hey! Preencha todos os campos para registro."

            return render_template("html_login/cadastro.html", erro=erro)
        
        try:
            usuario_id = self.usuario_service.cadastrar(
                usuario=usuario,
                senha=senha,
                data_nascimento=nascimento,
                perfil="usuario"
            )

            # self.auditoria_service.registrar(
            #     usuario_id=None,
            #     acao="CADASTRO",
            #     entidade="USUARIO",
            #     entidade_id=usuario_id,
            #     descricao="Usuário cadastrado",
            # )
            
        except ValueError as e:
            return render_template("html_login/cadastro.html", erro=str(e))
        
        sucesso = "Cadastro realizado! Faça login."

        return render_template("html_login/login.html", sucesso=sucesso)