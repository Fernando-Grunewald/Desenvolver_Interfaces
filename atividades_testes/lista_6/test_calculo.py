# Exercício 5 
# Crie uma classe chamada Calculadora que possua métodos responsáveis por 
# realizar as operações de soma, subtração, multiplicação e divisão. Em seguida, 
# desenvolva uma Fixture chamada calculadora utilizando o decorator 
# @pytest.fixture, responsável por disponibilizar uma instância da classe 
# Calculadora para os testes. Crie um arquivo chamado test_calculadora.py para 
# desenvolver testes automatizados utilizando o Pytest. Implemente quatro funções 
# de teste: test_somar, test_subtrair, test_multiplicar e test_dividir. Cada função 
# deverá utilizar o decorator @pytest.mark.parametrize para testar diferentes 
# conjuntos de valores, incluindo pelo menos quatro combinações para cada 
# operação. Utilize os parâmetros valor1, valor2 e esperado para representar os 
# valores utilizados em cada execução. No teste de divisão, considere diferentes 
# divisões válidas, evitando a divisão por zero. Utilize a Fixture para disponibilizar a 
# calculadora e a instrução assert para verificar os resultados de cada operação. 
# Execute os testes pelo terminal utilizando o comando pytest -v.

import pytest

class Calculadora():
    def somar(self, valor_1, valor_2):
        return valor_1 + valor_2

    def subtrair(self, valor_1, valor_2):
        return valor_1 - valor_2
    
    def multiplicar(self, valor_1, valor_2):
        return valor_1 * valor_2
    
    def dividir(self, valor_1, valor_2):
        return valor_1 / valor_2

@pytest.fixture()
def calculadora():
    return Calculadora()

@pytest.mark.parametrize(
    "valor_1, valor_2, resultado",
    [
        (22, 0, 22),
        (-3, 6, 3),
        (239.3, 140.2, 379.5),
        (7200, 1, 7201),
    ]
)
   
def test_somar(calculadora, valor_1, valor_2, resultado):
    assert calculadora.somar(valor_1, valor_2) == resultado
    
@pytest.mark.parametrize(
    "valor_1, valor_2, resultado",
    [
        (11, 1, 10),
        (7.3, 2.3, 5.0),
        (200, 50, 150),
        (0, 39, -39),
    ]
)
    
def test_subtrair(calculadora, valor_1, valor_2, resultado):
    assert calculadora.subtrair(valor_1, valor_2) == resultado
    
@pytest.mark.parametrize(
    "valor_1, valor_2, resultado",
    [
        (200, 10, 2000),
        (15, 3, 45),
        (1.5, 6, 9),
        (555, 0, 0),
    ]
)
    
def test_multiplicar(calculadora, valor_1, valor_2, resultado):
    assert calculadora.multiplicar(valor_1, valor_2) == resultado

@pytest.mark.parametrize(
    "valor_1, valor_2, resultado",
    [
        (200, 10, 20),
        (125, 25, 5),
        (9, 3, 3),
        (81, 9, 9),
    ]
)
    
def test_dividir(calculadora, valor_1, valor_2, resultado):
    assert calculadora.dividir(valor_1, valor_2) == resultado