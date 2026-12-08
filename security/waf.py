from flask import request
from security.brasil_ip import ValidadorIP

def configurar_waf(app):
    validador_ip = ValidadorIP()

    @app.before_request
    def verificar_ip():
        ip = request.remote_addr

        if not ip:
            return "IP não identificado.", 403
        
        if not validador_ip.ip_autorizado(ip):
            app.logger.warning("Ip bloqueado: %s | rota=%s | metodo=%s",
                ip,
                request.path,
                request.method  
            )

            return "Acesso não autorizado.", 403
        
        app.logger.info("Ip Autorizado: %s | rota=%s",
            ip,
            request.path
        )