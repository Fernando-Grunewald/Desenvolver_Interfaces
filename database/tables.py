import bcrypt
from dotenv import load_dotenv
import os
load_dotenv()

from database.sql.triggers.ratelimit_trigger import (RateLimitTrigger,)

from database.sql.triggers.cadastro_trigger import (UsuarioCadastroTrigger,)
from database.sql.triggers.login_trigger import (LoginTrigger,)

class BancoTabelas:
    def __init__(self, banco):
        self.banco = banco

    def criar_tabelas(self):
        self._criar_tabela_usuarios()
        self._criar_tabela_logins()
        self._criar_tabela_rate_limit()
        self._criar_tabela_auditoria()
        self._criar_triggers()
        
        self._criar_tabela_imagens()
        self.criar_indices()
        self.usuario_admin()

    def _criar_tabela_usuarios(self):
        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INT AUTO_INCREMENT PRIMARY KEY,
                usuario VARCHAR(255) UNIQUE NOT NULL,
                senha VARCHAR(255) NOT NULL,
                data_nascimento DATE NOT NULL,
                perfil VARCHAR(50) NOT NULL DEFAULT 'usuario'          
            )
        """)
    
    def _criar_tabela_logins(self):    
        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS logins (
                id INT AUTO_INCREMENT PRIMARY KEY,
                usuario_id INT NOT NULL,
                data_hora TIMESTAMP NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE CASCADE
            )
        """)


    def _criar_tabela_rate_limit(self):
        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS rate_limit (
                id INT AUTO_INCREMENT PRIMARY KEY,
                usuario_id INT NULL,
                ip VARCHAR(45) NOT NULL,
                rota VARCHAR(255) NOT NULL,
                metodo VARCHAR(10) NOT NULL,
                limite VARCHAR(50) NOT NULL,
                data_hora DATETIME NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,
                motivo VARCHAR(255),
                FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE SET NULL
            )
        """)

    def _criar_tabela_auditoria(self):
        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS auditoria (
                id INT AUTO_INCREMENT PRIMARY KEY,
                usuario_id INT NULL,
                acao VARCHAR(50) NOT NULL,
                entidade VARCHAR(50) NOT NULL,
                entidade_id INT NULL,
                descricao VARCHAR(255),
                ip VARCHAR(45),
                data_hora DATETIME NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE SET NULL)
            """)

    def usuario_admin(self):
        resultado = self.banco.consultar_um(
            """SELECT id FROM usuarios WHERE usuario =%s""",
            ("fer@gmail.com",)
        )

        if not resultado:
            senha_hash = bcrypt.hashpw(
                "Fernando123*".encode(),
                bcrypt.gensalt()).decode()
            
            self.banco.executar(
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
                )
                """,
                (
                    "fer@gmail.com",
                    senha_hash,
                    "2005-12-25",
                    "administrador"
                )
            )

    def _criar_tabela_imagens(self):
        self.banco.executar("""
            CREATE TABLE IF NOT EXISTS imagens (
                id INT NOT NULL AUTO_INCREMENT,
                usuario_id INT NOT NULL,
                nome VARCHAR(255) NOT NULL,
                tipo VARCHAR(50) NOT NULL,
                formato VARCHAR(10) NOT NULL,
                tamanho_original INT NOT NULL,
                dados LONGTEXT NOT NULL,
                data_hora DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
                
                PRIMARY KEY (id),
                UNIQUE KEY usuario_imagem (usuario_id),
                CONSTRAINT imagens_ibfk_1
                    FOREIGN KEY (usuario_id)
                    REFERENCES usuarios(id)
                    ON DELETE CASCADE
            ) ENGINE=InnoDB
            DEFAULT CHARSET=utf8mb4
            COLLATE=utf8mb4_general_ci;
                """)
        
    def criar_indice(self, tabela, indice, colunas):
        resultado = self.banco.consultar_um(
            """
            SELECT COUNT(*)
            FROM information_schema.statistics
            WHERE table_schema = DATABASE()
            AND table_name = %s
            AND index_name = %s
            """,
            (tabela, indice)
        )

        if resultado and resultado[0] == 0:
            self.banco.executar(f"CREATE INDEX {indice} ON {tabela} ({colunas})")

    def criar_indices_usuarios(self):
        self.criar_indice("usuarios", "idx_usuarios_cargo", "perfil")

    def criar_indices_logins(self):
        self.criar_indice("logins", "idx_logins_usuario_id", "usuario_id")
        self.criar_indice("logins", "idx_logins_data_hora", "data_hora")

    def criar_indices_rate_limit(self):
        self.criar_indice("rate_limit", "idx_rate_limit_ip", "ip")
        self.criar_indice("rate_limit", "idx_rate_limit_rota", "rota")
        self.criar_indice("rate_limit", "idx_rate_limit_usuario_id", "usuario_id")
        self.criar_indice("rate_limit", "idx_rate_limit_motivo", "motivo")
        self.criar_indice("rate_limit", "idx_rate_limit_data_hora", "data_hora")
        
    def criar_indices_auditoria(self):
        self.criar_indice("auditoria", "idx_auditoria_usuario_id", "usuario_id")
        self.criar_indice("auditoria", "idx_auditoria_entidade", "entidade")
        self.criar_indice("auditoria", "idx_auditoria_entidade_id", "entidade_id")
        self.criar_indice("auditoria", "idx_auditoria_ip", "ip")
        self.criar_indice("auditoria", "idx_auditoria_data_hora", "data_hora")

    def criar_indices(self):
        self.criar_indices_usuarios()
        self.criar_indices_logins()
        self.criar_indices_rate_limit()
        self.criar_indices_auditoria()

    def _criar_triggers(self):

            trigger_rate = RateLimitTrigger(self.banco)
            trigger_rate.criar()

            trigger_login = LoginTrigger(self.banco)
            trigger_login.criar()

            trigger_cadastro = UsuarioCadastroTrigger(self.banco)
            trigger_cadastro.criar()

