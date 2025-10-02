# 2-Crie um programa que solicita a idade de uma pessoa e classifica-a em uma das seguintes
# categorias:

# Até 12 anos: "Criança"

# Entre 13 e 17 anos: "Adolescente"

# Entre 18 e 59 anos: "Adulto"

# 60 anos ou mais: "Idoso"

idade = int(input("Digite a sua idade: "))

if idade <= 12: 
  print("Criança")
elif idade <= 17:
  print("Adolescente")
elif idade <= 59:
  print("Adulto")
else:
  print("Idoso")