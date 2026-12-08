class UsuarioCadastroTrigger:
    def __init__(self, banco):
        self.banco = banco

    def criar(self):
        nome = "trg_cadastro_usuario"

        existente = self.banco.consultar_um(
            """
            SELECT COUNT(*)
            FROM information_schema.triggers
            WHERE trigger_schema = DATABASE()
              AND trigger_name = %s
            """,
            (nome,),
        )

        if existente and existente[0] > 0:
            return

        self.banco.executar(
            """
            CREATE TRIGGER trg_cadastro_usuario
            AFTER INSERT ON usuarios
            FOR EACH ROW
            INSERT INTO auditoria (
                usuario_id,
                acao,
                entidade,
                entidade_id,
                descricao,
                ip
            )
            VALUES (
                NEW.id,
                'CADASTRO',
                'USUARIO',
                NEW.id,
                CONCAT('Novo usuário registrado: ', NEW.usuario),
                NULL
            )
            """
        )