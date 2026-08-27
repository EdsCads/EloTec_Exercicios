# Faça um codigo que analise o frete de uma loja
# O sistema deve receber o valor da compra e analisar
# Se o valor da compra for maior que 300 o frete será gratuito
# Se não o custo do frete será e 50 reais

compra = float(input("Digite o valor da compra:"))
if compra < 300:
    print("Valor do frete será de 50 reais")
else:
    print("Valor da compra será gratuita")