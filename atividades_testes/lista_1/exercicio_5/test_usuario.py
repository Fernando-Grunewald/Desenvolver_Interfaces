from lista_1.exercicio_5.usuario import Cadastro

def test_CadastroValido():
    cadastro = Cadastro("Fernandinho")
    assert cadastro == True

def test_CadastroInvalido():
    cadastro = Cadastro("Alice")
    assert cadastro == False
    