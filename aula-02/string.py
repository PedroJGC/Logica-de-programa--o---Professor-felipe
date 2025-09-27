string = "manipulação de strings"

# Concatenação
print(string + " em Python")

# Substituição
sub = string.replace("strings", "python")
print(sub)

# Contagem de caracteres
print(string.count("a"))

# upper e lower
print(string.upper())
print(string.lower())

# remover espaços
str1 = "   remover espaços   "
print(str1)
print(str1.strip())

# fatiando strings
texto = "Programação"
print(texto[0:7])
print(texto[:7])
print(texto[4:])
print(texto[-3:])
