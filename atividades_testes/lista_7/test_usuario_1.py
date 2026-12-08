import pytest
import sys

class Usuario:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
        
    def maior_de_idade(self):
        if self.idade >= 18:
            return True
        else:
            return False
        
@pytest.mark.skipif(sys.version_info < (3,10), reason="Versão do python inferior a 3.10")
def test_maior_de_idade():
    usuario = Usuario("Fernando", 20)
    assert usuario.maior_de_idade() == True
