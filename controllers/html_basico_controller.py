from flask import render_template
from controllers.base_controller import BaseController

class HTMLBasicoController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ("/", "home", self.proteger_rota(self.home))
        ]
        super().__init__(app)

    def home(self):
        return render_template("html_principal/home.html")