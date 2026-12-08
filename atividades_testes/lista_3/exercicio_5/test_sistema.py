def test_usuario_nome(usuario):
    assert usuario.nome == "Fernando"

def test_usuario_email(usuario):
    assert usuario.email == "fegrunevald@gmail.com"

def test_obter_nome(sistema):
    usuario_nome = sistema.obter_nome_usuario()
    assert usuario_nome == "Fernando"