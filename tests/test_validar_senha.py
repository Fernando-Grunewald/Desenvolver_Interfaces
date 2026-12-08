import pytest
from contextlib import nullcontext

class TesteSenha():
    def __init__(self, senha):
        self.senha = senha
        
    def validar_senha(self):
        if self.senha is None or self.senha == "":
            raise ValueError("Digite uma senha!")
        if len(self.senha.strip()) < 6:
            raise ValueError("Sua senha precisa de no mínimo 6 caracteres.")
        if not any(caractere.isupper() for caractere in self.senha):
            raise ValueError("Sua senha precisa de uma letra em caixa alta.")
        if not any(caractere.isdigit() for caractere in self.senha):
            raise ValueError("Sua senha precisa de algum número.")
        return True
    
#------------------------------------------------------------------------------

def test_senha_valida():
    senha_valida = TesteSenha("Tails123")

    assert senha_valida.validar_senha() is True

def test_senha_invalida_min_6():
    senha_invalida = TesteSenha("    Tas     ")

    with pytest.raises(ValueError, match="Sua senha precisa de no mínimo 6 caracteres."):
        senha_invalida.validar_senha()

def test_senha_invalida_caixa_alta():
    senha_invalida = TesteSenha("tails123")

    with pytest.raises(ValueError, match="Sua senha precisa de uma letra em caixa alta."):
        senha_invalida.validar_senha()

def test_senha_invalida_sem_numero():
    senha_invalida = TesteSenha("Taails")

    with pytest.raises(ValueError, match="Sua senha precisa de algum número."):
        senha_invalida.validar_senha()

#------------------------------------------------------------------------------

@pytest.mark.parametrize(
    "senha_digitada, erro, valida",
    [
        ("Fernandinho123456", nullcontext(), True),
        ("fe       ", pytest.raises(ValueError, match="Sua senha precisa de no mínimo 6 caracteres."), None),
        (None, pytest.raises(ValueError, match="Digite uma senha!"), None),
        ("", pytest.raises(ValueError, match="Digite uma senha!"), None),
        ("pythonzinho123", pytest.raises(ValueError, match="Sua senha precisa de uma letra em caixa alta."), None),
        ("SenhaFortee", pytest.raises(ValueError, match="Sua senha precisa de algum número."), None),
    ]
)

def test_validar_senhas(senha_digitada, erro, valida):
    senha = TesteSenha(senha_digitada)
    with erro:
        assert senha.validar_senha() is valida