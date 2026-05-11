import json
import os

ARQUIVO = "usuarios.json"


# Inicializa arquivo JSON
def inicializar_arquivo():

    if not os.path.exists(ARQUIVO):

        with open(ARQUIVO, "w") as arquivo:
            json.dump([], arquivo)


# Remove caracteres especiais do CPF
def limpar_cpf(cpf):

    return cpf.replace(".", "").replace("-", "").strip()


# Verifica se todos os números são iguais
def cpf_repetido(cpf):

    return cpf == cpf[0] * 11


# Calcula dígito verificador
def calcular_digito(cpf, peso_inicial):

    soma = 0
    peso = peso_inicial

    for numero in cpf:

        soma += int(numero) * peso
        peso -= 1

    resto = (soma * 10) % 11

    return 0 if resto == 10 else resto


# Validação completa do CPF
def validar_cpf(cpf):

    cpf = limpar_cpf(cpf)

    # Deve possuir 11 números
    if not cpf.isdigit():
        return False

    if len(cpf) != 11:
        return False

    # Elimina CPFs repetidos
    if cpf_repetido(cpf):
        return False

    # Calcula primeiro dígito
    primeiro_digito = calcular_digito(cpf[:9], 10)

    # Calcula segundo dígito
    segundo_digito = calcular_digito(cpf[:10], 11)

    # Verifica se os dígitos estão corretos
    if int(cpf[9]) != primeiro_digito:
        return False

    if int(cpf[10]) != segundo_digito:
        return False

    return True


# Cadastro de usuário
def cadastrar_usuario(usuario, senha, cpf, tipo):

    tipos_validos = ["cliente", "entregador", "administrador"]

    if tipo not in tipos_validos:
        return "Tipo de usuário inválido."

    cpf = limpar_cpf(cpf)

    if not validar_cpf(cpf):
        return "CPF inválido."

    with open(ARQUIVO, "r") as arquivo:
        usuarios = json.load(arquivo)

    for u in usuarios:

        if u["usuario"] == usuario:
            return "Usuário já cadastrado."

        if u["cpf"] == cpf:
            return "CPF já cadastrado."

    novo_usuario = {
        "usuario": usuario,
        "senha": senha,
        "cpf": cpf,
        "tipo": tipo
    }

    usuarios.append(novo_usuario)

    with open(ARQUIVO, "w") as arquivo:
        json.dump(usuarios, arquivo, indent=4)

    return "Usuário cadastrado com sucesso!"