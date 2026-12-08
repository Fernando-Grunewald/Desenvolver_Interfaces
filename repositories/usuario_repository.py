from database.connection import BancoMySQL
# precisa importar o banco (database connection) e usar de atributo

class UsuarioRepository:
    def __init__(self, banco):
        self.db = banco

    def buscar_por_usuario(self, usuario):
        return self.db.consultar_um(
            """
            SELECT
                id,
                usuario,
                senha,
                data_nascimento,
                perfil
            FROM usuarios
            WHERE usuario = %s
            """,
            (usuario,)
        )
    
    def buscar_por_id(self, usuario_id):
        return self.db.consultar_um(
            """
            SELECT
                id,
                usuario,
                data_nascimento,
                perfil
            FROM usuarios
            WHERE id = %s
            """,
            (usuario_id,)
            )
    
    def listar_todos(self):
        return self.db.consultar(
            """
            SELECT
                id,
                usuario,
                data_nascimento,
                perfil
            FROM usuarios
            ORDER BY id
            """
        )
    
    def criar(self, usuario, senha_hash, data_nascimento, perfil="usuario"):
        self.db.executar(
            """
            INSERT INTO usuarios
            (
                usuario,
                senha,
                data_nascimento,
                perfil    
            )
            VALUES
            (
                %s,
                %s,
                %s,
                %s
            )""",
            (
                usuario,
                senha_hash,
                data_nascimento,
                perfil
            )
        )
        return self.db.cursor.lastrowid

    def existe(self, usuario):
        resultado = self.db.consultar_um(
            """
            SELECT id
            FROM usuarios
            WHERE usuario = %s
            """,
            (usuario,)
        )

        return resultado is not None
    
    def excluir(self, usuario_id):
        self.db.executar(
            """
            DELETE FROM usuarios
            WHERE id = %s
            """,
            (usuario_id,)
        )

    def atualizar(self, usuario_id, usuario, data_nascimento, perfil, senha_hash=None):
        if senha_hash:
            self.db.executar(
                """
                UPDATE usuarios
                SET
                    usuario = %s,
                    senha = %s,
                    data_nascimento = %s,
                    perfil = %s
                WHERE id = %s
                """,
                (
                    usuario,
                    senha_hash,
                    data_nascimento,
                    perfil,
                    usuario_id
                )
            )

        else:
            self.db.executar(
                """
                UPDATE usuarios
                SET
                    usuario = %s,
                    data_nascimento = %s,
                    perfil = %s
                WHERE id = %s
                """,
                (
                    usuario,
                    data_nascimento,
                    perfil,
                    usuario_id
                )
            )

    def atualizar_perfil(self, usuario_id, usuario, data_nascimento, senha_hash=None):
        if senha_hash:
            self.db.executar(
                """
                UPDATE usuarios
                SET
                    usuario = %s,
                    senha = %s,
                    data_nascimento = %s
                WHERE id = %s
                """,
            )

        else:
            self.db.executar(
                """
                UPDATE usuarios
                SET
                    usuario = %s,
                    data_nascimento = %s
                WHERE id = %s
                """,
                (
                    usuario,
                    data_nascimento,
                    usuario_id
                )
            )

    def pesquisar(self, termo):
        return self.db.consultar(
            """
            SELECT
                id,
                usuario,
                data_nascimentom
                perfil
            FROM usuarios
            WHERE usuario LIKE %s
            ORDER BY usuario
            """,
            (f"%{termo}%",)
        )
    
    def salvar_imagem(self, usuario_id, imagem):
        self.db.executar(
            """
            INSERT INTO imagens
            (
                usuario_id,
                nome,
                tipo,
                formato,
                tamanho_original,
                dados
            )
            VALUES
            (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s
            )
            ON DUPLICATE KEY UPDATE
                nome = VALUES(nome),
                tipo = VALUES(tipo),
                formato = VALUES(formato),
                tamanho_original = VALUES(tamanho_original),
                dados = VALUES(dados),
                data_hora = CURRENT_TIMESTAMP
            """,
            (
                usuario_id,
                imagem["nome"],
                imagem["tipo"],
                imagem["formato"],
                imagem["tamanho_original"],
                imagem["dados"]
            )
        )
    
    def buscar_imagem(self, usuario_id):
        return self.db.consultar_um(
            """
            SELECT
                nome,
                tipo,
                dados
            FROM imagens
            WHERE usuario_id = %s
            """,
            (usuario_id,)
        )

        
        