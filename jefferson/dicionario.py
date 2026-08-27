# da linha 7 a 12 está sendo criado um dicionario descrevendo uma pessoa 
# da limha 13 a 16 está mostrando o codigo 
# da linha 18 a 19 está substituindo alguns itens
# a linha 20  está deletando um dos itens com a funcão "del"
# da linha 22 a 23 ta loopando todos os itens do dicionario
# da limha 25 a 33 está adicionando alguns pontos e mostrando logo após o dicionario
sobre_eu = {
    "nome": "jefferson",
    "idade": 17,
    "altura": 1.88,
    "peso": "71 kilos"
}
print(sobre_eu["nome"])
print(sobre_eu["idade"])
print(sobre_eu["altura"])
print(sobre_eu["peso"])

sobre_eu["idade"] = 19
sobre_eu["nome"] = "jeff"
del sobre_eu["peso"]

for chave, valor in sobre_eu.items():
    print(f"{chave}: {valor}")

dados = {

    "ponto_1": {"altura": 1.90, "peso": 65},
    "ponto_2": {"altura": 1.67, "peso": 80}

}

print(dados["ponto_1"]["altura"])
print(dados["ponto_2"]["peso"])




