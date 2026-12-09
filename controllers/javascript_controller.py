from flask import render_template
from controllers.base_controller import BaseController

class JavaScriptController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ("/javascript", "javascript_exercicios", self.exercicios),
            ("/javascript/js_ex1", "js_ex1", self.ex1),
            ("/javascript/js_ex2", "js_ex2", self.ex2),
            ("/javascript/js_ex3", "js_ex3", self.ex3),
            ("/javascript/js_ex4", "js_ex4", self.ex4),
            ("/javascript/js_ex5", "js_ex5", self.ex5),
            ("/javascript/js_ex6", "js_ex6", self.ex6),
            ("/javascript/js_ex7", "js_ex7", self.ex7),
            ("/javascript/js_ex8", "js_ex8", self.ex8),

        ]

        super().__init__(app)

    def exercicios(self):
        return render_template("html_javascript/javascript_exercicios.html")
    
    def ex1(self):
        return render_template("html_javascript/js_ex1.html")
    
    def ex2(self):
        return render_template("html_javascript/js_ex2.html")
    
    def ex3(self):
        return render_template("html_javascript/js_ex3.html")
    
    def ex4(self):
        return render_template("html_javascript/js_ex4.html")
    
    def ex5(self):
        return render_template("html_javascript/js_ex5.html")
    
    def ex6(self):
        return render_template("html_javascript/js_ex6.html")
    
    def ex7(self):
        return render_template("html_javascript/js_ex7.html")
    
    def ex8(self):
        return render_template("html_javascript/js_ex8.html")
