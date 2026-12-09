from flask import Flask, session, request, render_template
from dotenv import load_dotenv
import os

from controllers.html_basico_controller import HTMLBasicoController
from controllers.login_controller import LoginController
from controllers.usuario_controller import UsuarioController
from controllers.auditoria_controller import AuditoriaController
from controllers.javascript_controller import JavaScriptController

from database.connection import BancoMySQL
from database.tables import BancoTabelas

from flask_limiter import Limiter
from repositories.ratelimit_repository import RateLimitRepository
from services.ratelimit_service import RateLimitService
from flask_limiter.util import get_remote_address

from flask_wtf.csrf import CSRFProtect, generate_csrf

load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv("SECRET_KEY", "chave123")

app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

csrf = CSRFProtect(app)

app.jinja_env.globals["csrf_token"] = generate_csrf

@app.after_request

def adicionar_headers_seguranca(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = ("geolocation=(), microphone=(), camera=()")
    response.headers["Content-Security-Policy"] = (
        "default-src 'self';"
        "script-src 'self';"
        "style-src 'self';"
        "img-src 'self' data:;"
        "font-src 'self';"
        "object-src 'none';"
        "base-uri 'self';"
        "form-action 'self';"
        "frame-ancestors 'self';"
    )
    return response

db = BancoMySQL()
tabelas = BancoTabelas(db)
tabelas.criar_tabelas()

ratelimit_repository = RateLimitRepository(db)
ratelimit_service = RateLimitService(ratelimit_repository)

max_requisicoes = 100

periodo = "minute"
"second"
"minute"
"hour"
"day"
"month"

limiter = Limiter(
    key_func=get_remote_address,
    default_limits=[f"{max_requisicoes} per {periodo}"] # maximo de requisições por minuto
)

limiter.init_app(app)

@app.errorhandler(429)
def limite_excedido(e):
    ratelimit_service.registrar_bloqueio(
        usuario_id=session.get("usuario_id"),
        ip=request.remote_addr,
        rota=request.path,
        metodo=request.method,
        limite=str(e.description),
        motivo="Limite de tentativas de login excedido"
    )
    return render_template("html_login/429.html", erro=e), 429

LoginController(app)
HTMLBasicoController(app)
UsuarioController(app)
AuditoriaController(app)
JavaScriptController(app)

if __name__ == "__main__":
    app.run(debug=True)