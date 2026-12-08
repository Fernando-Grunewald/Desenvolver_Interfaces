# Exercício 6 
# Crie uma classe chamada Usuario que receba os atributos nome e email por meio 
# do construtor __init__. Desenvolva métodos responsáveis por validar o nome e 
# verificar se o email contém o caractere @. Em seguida, crie um arquivo chamado 
# test_usuario.py para desenvolver testes automatizados utilizando o Pytest. 
# Implemente uma classe de testes chamada TestUsuario e aplique o Marker 
# personalizado @pytest.mark.smoke diretamente sobre ela, classificando todos os 
# seus métodos como testes essenciais. Implemente as funções test_validar_nome 
# e test_validar_email, utilizando a instrução assert para verificar os resultados 
# esperados. Adicione também o Marker @pytest.mark.slow em um dos métodos de 
# teste. Registre os Markers no arquivo pytest.ini. Execute os testes pelo terminal 
# utilizando o comando pytest -v -m "smoke and not slow" e observe como o Pytest 
# seleciona os testes de acordo com as classificações aplicadas.

import pytest

class Usuario:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    def validar_nome(self):
        if self.nome is not None:
            nome = self.nome.strip()
            if len(nome) >= 3:
                return True
            else:
                return False
        else:
            return False
   
    def validar_email(self):
        return "@" in self.email
    
@pytest.mark.smoke
class TestUsuario:
    def test_validar_nome(self):
        usuario = Usuario("tails", "tails.alves@hotmail.com")
        assert usuario.validar_nome() == True

    @pytest.mark.slow
    def test_validar_email(self):
        usuario = Usuario("tails", "tails.alves@hotmail.com")
        assert usuario.validar_email() == True
    