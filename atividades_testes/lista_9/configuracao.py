class Configuracao:
    ambiente = "producao"

def obter_ambiente():
    return Configuracao.ambiente

CONFIG = {
    "ambiente": "producao",
    "debug": False,
}

def obter_configuracao():
    return CONFIG["ambiente"]