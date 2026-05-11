from app import app


# =========================
# Configuração de Teste
# =========================
app.testing = True
cliente = app.test_client()


# =========================
# Teste da Página Inicial
# =========================
def test_pagina_inicial():

    resposta = cliente.get("/")

    assert resposta.status_code == 200


# =========================
# Teste de Login Correto
# =========================
def test_login_sucesso():

    resposta = cliente.post(
        "/login",
        data={
            "usuario": "admin",
            "senha": "python123"
        }
    )

    assert b"Login realizado com sucesso!" in resposta.data


# =========================
# Teste de Login Incorreto
# =========================
def test_login_incorreto():

    resposta = cliente.post(
        "/login",
        data={
            "usuario": "admin",
            "senha": "errada"
        }
    )

    assert b"Usu\xc3\xa1rio ou senha incorretos." in resposta.data