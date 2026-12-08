class LoginTrigger:
    def __init__(self, banco):
        self.banco = banco

    def criar(self):
        nome = "trg_login"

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
            CREATE TRIGGER trg_login
            AFTER INSERT ON logins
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
                NEW.usuario_id,
                'LOGOU_COM_SUCESSO',
                'LOGIN',
                NEW.id,
                'Login efetuado no sistema',
                NULL
            )
            """
        )