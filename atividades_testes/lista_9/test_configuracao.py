from configuracao import Configuracao, obter_ambiente

def test_obter_ambiente(monkeypatch):
    monkeypatch.setattr(Configuracao, "ambiente", "teste")
    resultado = obter_ambiente()

    assert resultado == "teste"
    
#---------------------------------------------------------
    
from configuracao import CONFIG, obter_configuracao


def test_configuracao(monkeypatch):
    monkeypatch.setitem(CONFIG, "ambiente", "teste")

    resultado = obter_configuracao()

    assert resultado == "teste"