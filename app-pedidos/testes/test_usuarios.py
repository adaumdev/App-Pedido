import unittest
import json
import os

from usuarios import (
    validar_cpf,
    cadastrar_usuario,
    inicializar_arquivo
)

ARQUIVO = "usuarios.json"


class TestUsuarios(unittest.TestCase):

    # Executa antes de cada teste
    def setUp(self):

        # Reinicia arquivo JSON
        with open(ARQUIVO, "w") as arquivo:
            json.dump([], arquivo)

        inicializar_arquivo()

    # TESTE CPF VÁLIDO
    def test_validar_cpf_valido(self):

        cpf = "52998224725"

        self.assertTrue(validar_cpf(cpf))

    # TESTE CPF INVÁLIDO
    def test_validar_cpf_invalido(self):

        cpf = "11111111111"

        self.assertFalse(validar_cpf(cpf))

    # TESTE CADASTRO COM SUCESSO
    def test_cadastrar_usuario_sucesso(self):

        resultado = cadastrar_usuario(
            "joao",
            "123",
            "52998224725",
            "cliente"
        )

        self.assertEqual(
            resultado,
            "Usuário cadastrado com sucesso!"
        )

    # TESTE USUÁRIO DUPLICADO
    def test_usuario_duplicado(self):

        cadastrar_usuario(
            "joao",
            "123",
            "52998224725",
            "cliente"
        )

        resultado = cadastrar_usuario(
            "joao",
            "456",
            "11144477735",
            "cliente"
        )

        self.assertEqual(
            resultado,
            "Usuário já cadastrado."
        )

    # TESTE CPF DUPLICADO
    def test_cpf_duplicado(self):

        cadastrar_usuario(
            "joao",
            "123",
            "52998224725",
            "cliente"
        )

        resultado = cadastrar_usuario(
            "maria",
            "456",
            "52998224725",
            "cliente"
        )

        self.assertEqual(
            resultado,
            "CPF já cadastrado."
        )

    # TESTE TIPO INVÁLIDO
    def test_tipo_invalido(self):

        resultado = cadastrar_usuario(
            "joao",
            "123",
            "52998224725",
            "gerente"
        )

        self.assertEqual(
            resultado,
            "Tipo de usuário inválido."
        )


if __name__ == "__main__":
    unittest.main()