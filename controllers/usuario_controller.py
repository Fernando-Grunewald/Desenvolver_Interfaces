from flask import render_template, request, redirect, url_for, session, Response

from controllers.base_controller import BaseController

from database.connection import BancoMySQL

from repositories.usuario_repository import UsuarioRepository
from repositories.auditoria_repository import AuditoriaRepository

from services.usuario_service import UsuarioService
from services.auditoria_service import AuditoriaService
from services.imagem_service import ImagemService
import base64

class UsuarioController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/usuarios','usuarios', self.listar,['GET'],'administrador'),
            ('/usuarios/cadastrar','cadastrar_usuario',self.cadastrar,['GET', 'POST'],'administrador' ),
            ('/usuarios/editar/<int:usuario_id>','editar_usuario',self.editar,['GET', 'POST'],'administrador' ),
            ('/usuarios/excluir/<int:usuario_id>', 'excluir_usuario', self.excluir, ['POST'], 'administrador'),
            ('/usuarios/excluir/<int:usuario_id>','confirmar_exclusao_usuario',self.confirmar_exclusao,['GET'],'administrador'),
            ('/perfil', 'perfil', self.editar_perfil, ['GET', 'POST'], 'autenticado'),
            ('/perfil/imagem', 'imagem_perfil',self.proteger_rota(self.imagem_perfil), ['GET'], 'autenticado'),
            ('/usuarios/<int:usuario_id>/imagem','imagem_usuario',self.proteger_rota(self.imagem_usuario),['GET'], 'administrador'),

        ]

        super().__init__(app)

        self.db = BancoMySQL()

        self.imagem_service = ImagemService()

        self.usuario_repository = UsuarioRepository(self.db)
        self.usuario_service = UsuarioService(self.usuario_repository)

        self.auditoria_repository = AuditoriaRepository(self.db)
        self.auditoria_service = AuditoriaService(self.auditoria_repository)

    def listar(self):
        usuarios = self.usuario_service.listar_todos()
        return render_template("html_usuarios/usuarios.html", usuarios=usuarios)
    
    def cadastrar(self):
        if request.method == 'POST':
            nome_usuario = request.form.get("usuario")
            senha = request.form.get("senha")
            confirmar_senha = request.form.get("confirmar_senha")
            data_nascimento = request.form.get("nascimento")
            perfil = request.form.get("perfil")

            if (not nome_usuario or not senha or not confirmar_senha or not data_nascimento or not perfil):
                return render_template("html_usuarios/cadastrar_usuario.html", erro="Preencha todos os campos.", dados=request.form)
        
            if senha != confirmar_senha:
                return render_template("html_usuarios/cadastrar_usuario.html", erro="As senhas não coincidem.", dados=request.form)

            try:
                usuario_id = self.usuario_service.cadastrar(usuario=nome_usuario, data_nascimento=data_nascimento, perfil=perfil, senha=senha)

                self.auditoria_service.registrar(usuario_id=session.get("usuario_id"), acao="CADASTRO", entidade="USUARIO", entidade_id=usuario_id, descricao= "Usuário cadastrado pelo admin", ip=request.remote_addr)

            except ValueError as e:
                return render_template("html_usuarios/cadastrar_usuario.html", erro=str(e), dados=request.form)

            return redirect(url_for("usuarios"))
        
        return render_template("html_usuarios/cadastrar_usuario.html")
    
    def editar(self, usuario_id):
        usuario = self.usuario_service.buscar_por_id(usuario_id)
        if not usuario:
            return "Usuário não encontrado", 404
        
        if request.method == 'POST':
            nome_usuario = request.form.get("usuario")
            data_nascimento = request.form.get("nascimento")
            perfil = request.form.get("perfil")
            senha = request.form.get("senha")
            confirmar_senha = request.form.get("confirmar_senha")
            imagem = request.files.get("imagem")

            if (not nome_usuario or not data_nascimento or not perfil):
                return render_template("html_usuarios/editar.html", usuario=usuario, erro="Preencha todos os campos.")
            
            if senha or confirmar_senha:
                if senha != confirmar_senha:
                    return render_template("html_usuarios/editar.html", usuario=usuario, erro="As senhas não coincidem.")

            try:
                dados_imagem = None

                if imagem and imagem.filename:
                    dados_imagem = self.imagem_service.validar(imagem)

                self.usuario_service.atualizar(usuario_id=usuario_id, usuario=nome_usuario, data_nascimento=data_nascimento, perfil=perfil, senha=senha, imagem=dados_imagem)
                
                alteracoes = []
                
                if usuario[1] != nome_usuario:
                    alteracoes.append(
                        f"Usuário alterado de "
                        f"'{usuario[1]}' para "
                        f"'{nome_usuario}'"
                    )
                if str(usuario[2]) != str(data_nascimento):
                    alteracoes.append(
                        f"Data de nascimento alterada de "
                        f"'{usuario[2]}' para "
                        f"'{data_nascimento}'"
                    )
                if usuario[3] != perfil:
                    alteracoes.append(
                        f"Perfil alterado de "
                        f"'{usuario[3]}' para "
                        f"'{perfil}'"
                    )
                if senha:

                    alteracoes.append(
                        "Senha alterada"
                    )

                if dados_imagem:
                    alteracoes.append(f"Imagem alterada para '{dados_imagem['nome']}'")

                if alteracoes:
                    descricao = "; ".join(
                        alteracoes
                    )
                    self.auditoria_service.registrar(
                        usuario_id=session.get(
                            "usuario_id"
                        ),
                        acao="ALTERACAO",
                        entidade="USUARIO",
                        entidade_id=usuario_id,
                        descricao=descricao,
                        ip=request.remote_addr
                    )

            except ValueError as e:
                return render_template("html_usuarios/editar.html", usuario=usuario, erro=str(e))

            return redirect(url_for("usuarios"))

        return render_template("html_usuarios/editar.html", usuario=usuario)
    
    def excluir(self, usuario_id):
        try:
            self.usuario_service.excluir(usuario_id)
            self.auditoria_service.registrar(
                usuario_id=session.get("usuario_id"),
                acao="EXCLUIU",
                entidade="USUARIO",
                entidade_id=usuario_id,
                descricao="Usuário excluído por admin",
                ip=request.remote_addr
            )

        except ValueError as e:
            return str(e), 404

        return redirect(url_for("usuarios"))
    
    def confirmar_exclusao(self, usuario_id):
        usuario = self.usuario_service.buscar_por_id(usuario_id)
        if not usuario:
            return "Usuário não encontrado", 404
        
        usuario_logado_id = session.get("usuario_id")
        if usuario_id == usuario_logado_id:
            return render_template("html_usuarios/confirmar_exclusao_usuario.html", usuario=usuario, erro="Você não pode excluir o próprio usuário.")
        
        return render_template("html_usuarios/confirmar_exclusao_usuario.html", usuario=usuario)
    
    def editar_perfil(self):
        usuario_id = session.get("usuario_id")
        usuario = self.usuario_service.buscar_por_id(usuario_id)

        if not usuario:
            return "Usuário não encontrado", 404
        
        if request.method == "POST":
            nome_usuario = request.form.get("usuario")
            data_nascimento = request.form.get("nascimento")
            senha = request.form.get("senha")
            confirmar_senha = request.form.get("confirmar_senha")
        
            if not nome_usuario or not data_nascimento:
                return render_template("html_usuarios/editar_perfil.html", usuario=usuario, erro="Preencha todos os campos.")
            
            if senha or confirmar_senha:
                if senha != confirmar_senha:
                    return render_template("html_usuarios/editar_perfil.html", usuario=usuario, erro="Suas senhas não coincidem.")

            imagem = request.files.get("imagem")

            try:
                dados_imagem = None

                if imagem and imagem.filename:
                    dados_imagem = self.imagem_service.validar(imagem)

                self.usuario_service.atualizar_perfil(usuario_id=usuario_id, usuario=nome_usuario, data_nascimento=data_nascimento, senha=senha, imagem=dados_imagem)

                alteracoes = []

                if usuario[1] != nome_usuario:
                    alteracoes.append(f"Usuario alterado de {usuario[1]} para {nome_usuario}!")

                if str(usuario[2]) != str(data_nascimento):
                    alteracoes.append(f"Data de nascimento alterada de {usuario[2]} para {data_nascimento}.")

                if senha:
                    alteracoes.append("Senha alterada!")

                if dados_imagem:
                    alteracoes.append(f"Imagem alterada para '{dados_imagem['nome']}'")

                if alteracoes:
                    descricao = "; ".join(alteracoes)

                    self.auditoria_service.registrar(
                        usuario_id=session.get("usuario_id"),
                        acao="EDITOU",
                        entidade="USUARIO",
                        entidade_id=usuario_id,
                        descricao=descricao,
                        ip=request.remote_addr
                    )
            
            except ValueError as e:
                return render_template("html_usuarios/editar_perfil.html", usuario=usuario, erro=str(e))
            return redirect("/")

        usuario = list(usuario)
        usuario[2] = usuario[2].strftime("%Y-%m-%d")
        return render_template("html_usuarios/editar_perfil.html", usuario=usuario,)

    def imagem_perfil(self):
        usuario_id = session.get("usuario_id")

        if not usuario_id:
            return "Usuário não autenticado", 401

        imagem = self.usuario_service.buscar_imagem(usuario_id)

        if not imagem:
            return "Imagem não encontrada", 404

        nome = imagem[0]
        tipo = imagem[1]
        dados_base64 = imagem[2]

        try:
            dados = base64.b64decode(dados_base64)

        except Exception:
            return "Imagem inválida", 500

        return Response(dados, mimetype=tipo, headers={"Content-Disposition": f'inline; filename="{nome}"'})

    def imagem_usuario(self, usuario_id):
        imagem = self.usuario_service.buscar_imagem(usuario_id)

        if not imagem:
            return "Imagem não encontrada", 404

        nome = imagem[0]
        tipo = imagem[1]
        dados_base64 = imagem[2]

        if not dados_base64:
            return "Imagem não encontrada", 404

        try:
            if isinstance(dados_base64, str):dados = base64.b64decode(dados_base64,validate=True)
            else:
                dados = dados_base64

        except Exception:
            return "Imagem inválida", 500

        return Response(dados, mimetype=tipo, headers={"Content-Disposition": f'inline; filename="{nome}"'})