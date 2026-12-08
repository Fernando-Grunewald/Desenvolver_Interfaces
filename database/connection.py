import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import os
load_dotenv()

class BancoMySQL:
    def __init__(self):
        nome_banco = os.getenv("DB_NAME")

        try:
            conexao = mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                port=int(os.getenv("DB_PORT"))
            )

            cursor = conexao.cursor()
            cursor.execute("""SELECT COUNT(*) FROM information_schema.SCHEMATA WHERE SCHEMA_NAME = %s""",(nome_banco,))
            num_results = cursor.fetchone()[0]

            if num_results == 0:

                cursor.execute(f"CREATE DATABASE {nome_banco}")
                print(f">> O BANCO '{nome_banco}' FOI CRIADO <<.")

            cursor.close()
            conexao.close()

            self.conexao= mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=nome_banco,
                port=int(os.getenv("DB_PORT")))
            self.cursor = self.conexao.cursor()

        except Error as e:
            print(f"Erro | Não foi possível se conectar ao MySQL: {e}")
            raise

    def executar(self, sql, parametros=None):
        try:
            self.cursor.execute(sql, parametros or ())
            self.conexao.commit()
        except Exception:
            self.conexao.rollback()
            raise

    def consultar(self, sql, parametros=None):
        self.conexao.commit()
        self.cursor.execute(sql,parametros or ())
        return self.cursor.fetchall()

    def consultar_um(self, sql, parametros=None):
        conexao = None
        cursor = None

        try:
           
            conexao = mysql.connector.connect(
                host=os.getenv("DB_HOST"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                database=os.getenv("DB_NAME"),
                port=int(os.getenv("DB_PORT", "3306")),
                connection_timeout=10
            )

            cursor = conexao.cursor(buffered=True)
            cursor.execute(sql, parametros or ())
            return cursor.fetchone()

        finally:
            if cursor is not None:
                cursor.close()

            if conexao is not None and conexao.is_connected():
                conexao.close()
    
    def fechar(self):
        if self.cursor:
            self.cursor.close()
        
        if self.conexao:
            self.conexao.close()

    def __del__(self):
        try:
            self.fechar()

        except Exception:
            pass
        