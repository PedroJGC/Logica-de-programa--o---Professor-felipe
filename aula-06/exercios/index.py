# 1. Cadastro de usuários

# Crie uma lista com os nomes de usuários do sistema:

# usuarios = ["admin", “ana", "joana", "marcos"]

# Percorra a lista e mostre todos os logins cadastrados.

print(" ")
print("Questão 1")

usuarios = ["admin", "ana", "joana", "marcos"]

for usuario in usuarios:
  print(f"Login: {usuario}")

# 2. Relatório de IDs de sessão

# Use um for com range() para gerar os IDs de sessão dos usuários de 1001 até 1004

print(" ")
print("Questão 2")

for i in range(1001, 1005):
  print(f"ID de sessão: {i}")

# 3. Verificação de senha padrão

# Percorra a string "123456" e mostre cada caractere, simulando a verificação da senha padrão

print(" ")
print("Questão 3")

senha = "123456"

for i in senha:
  print(f"Caractere: {i}")