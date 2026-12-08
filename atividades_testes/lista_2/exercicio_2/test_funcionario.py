from lista_2.exercicio_2.funcionario import Funcionario

def test_aumentar_salario():
    funcionario = Funcionario("Fernandu", 2000)

    funcionario_promovido = funcionario.aumentar_salario(10)

    assert funcionario_promovido == 2200


