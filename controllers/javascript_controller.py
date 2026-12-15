from flask import render_template
from controllers.base_controller import BaseController

class JavaScriptController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ("/javascript", "javascript_exercicios", self.exercicios),
            
            # Lista 1
            ("/javascript/lista_1/js_ex1", "js_list1_ex1", self.ex1),
            ("/javascript/lista_1/js_ex2", "js_list1_ex2", self.ex2),
            ("/javascript/lista_1/js_ex3", "js_list1_ex3", self.ex3),
            ("/javascript/lista_1/js_ex4", "js_list1_ex4", self.ex4),
            ("/javascript/lista_1/js_ex5", "js_list1_ex5", self.ex5),
            ("/javascript/lista_1/js_ex6", "js_list1_ex6", self.ex6),
            ("/javascript/lista_1/js_ex7", "js_list1_ex7", self.ex7),
            ("/javascript/lista_1/js_ex8", "js_list1_ex8", self.ex8),
            
            # Lista 2
            ("/javascript/lista_2/js_ex1.html", "js_list2_ex1", self.list2_ex1),
            ("/javascript/lista_2/js_ex2.html", "js_list2_ex2", self.list2_ex2),
            ("/javascript/lista_2/js_ex3.html", "js_list2_ex3", self.list2_ex3),
            ("/javascript/lista_2/js_ex4.html", "js_list2_ex4", self.list2_ex4),
            ("/javascript/lista_2/js_ex5.html", "js_list2_ex5", self.list2_ex5),
            ("/javascript/lista_2/js_ex6.html", "js_list2_ex6", self.list2_ex6),
            ("/javascript/lista_2/js_ex7.html", "js_list2_ex7", self.list2_ex7),
            ("/javascript/lista_2/js_ex8.html", "js_list2_ex8", self.list2_ex8),
            
            # Lista 3
            ("/javascript/lista_3/js_ex1.html", "js_list3_ex1", self.list3_ex1),
            
            # Lista 4
            ("/javascript/lista_4/js_ex1.html", "js_list4_ex1", self.list4_ex1),
        ]

        super().__init__(app)

    def exercicios(self):
        return render_template("html_javascript/javascript_exercicios.html")
    
    # Lista 1
    def ex1(self):
        return render_template("html_javascript/lista_1/js_ex1.html")
    def ex2(self):
        return render_template("html_javascript/lista_1/js_ex2.html")
    def ex3(self):
        return render_template("html_javascript/lista_1/js_ex3.html")
    def ex4(self):
        return render_template("html_javascript/lista_1/js_ex4.html")
    def ex5(self):
        return render_template("html_javascript/lista_1/js_ex5.html")
    def ex6(self):
        return render_template("html_javascript/lista_1/js_ex6.html")
    def ex7(self):
        return render_template("html_javascript/lista_1/js_ex7.html")
    def ex8(self):
        return render_template("html_javascript/lista_1/js_ex8.html")
    
    # Lista 2
    def list2_ex1(self):
        return render_template("html_javascript/lista_2/js_ex1.html")
    def list2_ex2(self):
        return render_template("html_javascript/lista_2/js_ex2.html")
    def list2_ex3(self):
        return render_template("html_javascript/lista_2/js_ex3.html")
    def list2_ex4(self):
        return render_template("html_javascript/lista_2/js_ex4.html")
    def list2_ex5(self):
        return render_template("html_javascript/lista_2/js_ex5.html")
    def list2_ex6(self):
        return render_template("html_javascript/lista_2/js_ex6.html")
    def list2_ex7(self):
        return render_template("html_javascript/lista_2/js_ex7.html")
    def list2_ex8(self):
        return render_template("html_javascript/lista_2/js_ex8.html")
    
    # Lista 3
    def list3_ex1(self):
        return render_template("html_javascript/lista_3/js_ex1.html")

    # Lista 4
    def list4_ex1(self):
        return render_template("html_javascript/lista_4/js_ex1.html")
