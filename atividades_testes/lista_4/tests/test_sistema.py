def test_objeto_usuario_nome(usuario):
    assert usuario.nome == "Carlos"

def test_obter_email(sistema):
    email = sistema.obter_email()

    assert email == "carlos@email.com"