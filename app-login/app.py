from flask import Flask, render_template, request
import json

app = Flask(__name__)

ARQUIVO = "usuarios.json"


# =========================
# Função de Login
# =========================
def fazer_login(usuario, senha):

    with open(ARQUIVO, "r") as arquivo:
        dados = json.load(arquivo)

    if usuario == dados["usuario"] and senha == dados["senha"]:
        return True

    else:
        return False


# =========================
# Página Inicial
# =========================
@app.route("/")
def index():
    return render_template("index.html")


# =========================
# Rota de Login
# =========================
@app.route("/login", methods=["POST"])
def login():

    usuario = request.form["usuario"]
    senha = request.form["senha"]

    if fazer_login(usuario, senha):
        return render_template("sucesso.html", usuario=usuario)

    else:
        return "Usuário ou senha incorretos."


# =========================
# Inicialização
# =========================
if __name__ == "__main__":
    app.run(debug=True)