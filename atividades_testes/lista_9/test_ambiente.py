from ambiente import obter_ambiente

def test_ambiente_teste(monkeypatch):
    monkeypatch.setenv("APP_ENV", "teste")

    assert obter_ambiente() == "teste"

def test_ambiente_ausente(monkeypatch):
    monkeypatch.delenv("APP_ENV", raising=False)

    assert obter_ambiente() is None