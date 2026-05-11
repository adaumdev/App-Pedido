from usuarios import inicializar_arquivo, cadastrar_usuario

inicializar_arquivo()

print("=== CADASTRO DE USUÁRIO ===")

usuario = input("Digite o usuário: ")
senha = input("Digite a senha: ")
cpf = input("Digite o CPF (somente números): ")
tipo = input("Digite o tipo (cliente, entregador, administrador): ")

resultado = cadastrar_usuario(usuario, senha, cpf, tipo)

print(resultado)