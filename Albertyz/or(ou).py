# Mostrando como funciona o or(ou) em um programa sobre a idade 
# Dando uma Entrada tanto na idade quanto no acompanha
idade = int(input("Digite sua idade:"))
acompanhado = input("Está acompanhado (S/N)?")

if (idade >= 18) or (acompanhado.upper() == "S"):
    print("Entrada permitida")

else:
    print("Entrada proíbida")

nome = "casa"

print(nome.upper()) # Todas as letras escritas serão Maiúsculos
# # Exemplo: "python".upper() resulta em "PYTHON".
print(nome.lower()) # Converte todos os caracteres da
#string para minúsculas Python
# Exemplo: "PYTHON".lower() resulta em "python".
print(nome.capitalize()) # Transforma a primeira letra
# da string em maiúscula e o restante em minúsculas Python
# Exemplo: "python".capitalize() resulta em "Python".
print(nome.title()) # Converte a primeira letra de
# cada palavra para maiúscula 
# Exemplo:"python é legal".title()
#  resulta em "Python É Legal".
print(nome.center(100, "-")) # Centraliza a string em um campo
# com o tamanho total de 100 caracteres
# preenchendo os espaços vazios com o caractere " - "
print(nome.find("a")) # Procura a primeira ocorrência do 
# caractere "a"
# e retorna o índice (posição) onde ele se encontra.
# Retorna -1 se a letra não for encontrada
print(nome.join("a")) # Insere a string nome entre cada
# caractere do iterável passado
# Como a string passada é apenas "a"
# o resultado será o próprio "a"
# (pois não há nada para intercalar). Um uso comum seria "-".
# join("python"), que resultaria em "p-y-t-h-o-n".