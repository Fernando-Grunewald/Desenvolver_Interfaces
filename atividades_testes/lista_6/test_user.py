# Exercício 4 
# Crie uma classe chamada Usuario que receba um atributo chamado nome por 
# meio do construtor __init__. Desenvolva um método chamado validar_nome que 
# verifique se o nome informado não é None, não está vazio, não contém apenas 
# espaços em branco e possui pelo menos três caracteres. O método deverá 
# retornar True quando o nome for válido e False quando não atender às condições 
# estabelecidas. Em seguida, crie um arquivo chamado test_usuario.py para 
# desenvolver testes automatizados utilizando o Pytest. Implemente uma função 
# chamada test_validar_nome utilizando o decorator @pytest.mark.parametrize 
# para testar diferentes situações, incluindo nomes válidos, nomes muito curtos, 
# strings vazias, strings contendo apenas espaços e valores None. Utilize pelo 
# menos sete conjuntos de dados para verificar os diferentes cenários. Utilize a 
# instrução assert para validar os resultados esperados.

import pytest

class Usuario:
    def __init__(self, nome):
        self.nome = nome
        
    def validar_nome(self):
        if self.nome is not None:
            nome = self.nome.strip() # .strip nao funciona em variáveis None, da erro :p
            if len(nome) >= 3:
                return True
            else:
                return False
        else:
            return False

@pytest.mark.parametrize(
    "nome, esperando",
    [
        ("Fernando Alves Grunevald", True),
        ("Fe", False),
        ("Maico Azevedo", True),
        ("Tê Tê", True),
        ("   ah    ", False),
        (None, False),
        ("", False),
     ]
)
        
def test_validar_nome(nome, esperando):
    user = Usuario(nome)
    
    assert user.validar_nome() is esperando